# /// script
# requires-python = ">=3.10"
# ///
"""Import screenshot-scoped Quiz 2 sets from review files, with provenance checks."""
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote

ROOT=Path(__file__).resolve().parents[1]
INPUT=ROOT/'classification/quiz2-screenshot'
SOURCES=ROOT/'sources/exam-papers'
EXPECTED={5:25,6:21,7:25,8:20}


def section_pattern(w):
    return r'(?m)(?=^## Priority \d+\s*$)' if w==5 else (r'(?m)(?=^### Priority \d+\.)' if w==6 else r'(?m)(?=^## \d+\. da5006_)')


def identities(w,text,manifest):
    parts=re.split(section_pattern(w),text)
    chosen=[]
    for block in parts[1:]:
        m=re.search(r'da5006_(20\d\dT\d)_(Q1|Q2|ET)_(NA|FN|AN)',block)
        q=re.search(r'(?i)(?:\bquestion\s+|\bQ)(\d+)',block)
        assert m and q,(w,block[:200])
        paper=m.group(0);number=int(q.group(1))
        matches=[r for r in manifest if r['source_paper']==paper and int(r['source_number'])==number]
        assert len(matches)==1,(paper,number)
        source=(SOURCES/(paper+'.md')).read_text()
        headings=list(re.finditer(r'(?m)^### Question '+str(number)+r'\b[^\n]*$',source))
        assert len(headings)==1,(paper,number,len(headings))
        assert str(matches[0]['question_id']) in source[headings[0].start():headings[0].start()+500],(paper,number,'ID mismatch')
        assert re.search(r'(?i)worked (?:answer|explanation)',block),(paper,number,'missing working')
        chosen.append((paper,number,str(matches[0]['question_id']),block))
    assert len({(p,n) for p,n,_,_ in chosen})==len(chosen)
    assert len(chosen)==EXPECTED[w],(w,len(chosen))
    return parts[0],chosen


def rewrite(text):
    for prefix in ('../../../PYQs/extracted/DL(CV) Extraction Bundle/WEEKWISE_PYQS/assets/',
                   '../../../PYQs/extracted/DL(CV) Extraction Bundle/assets/',
                   '../../../PYQs/extracted/DL%28CV%29%20Extraction%20Bundle/assets/'):
        text=text.replace(prefix,'../sources/exam-papers/assets/')
    text=re.sub(r'(?m)^(> [^\n]+:)\n(?=> - )',r'\1\n>\n',text)
    def image(m):
        target=unquote(m[2].strip('<>'))
        if target.startswith('assets/'):
            tail=target[len('assets/'):]
        elif '/assets/' in target:
            tail=target.split('/assets/',1)[1]
        else:
            return m.group(0)
        path=SOURCES/'assets'/tail
        assert path.is_file(),f'missing scan {path}'
        return f'![{m[1]}](../sources/exam-papers/assets/{tail})'
    text=re.sub(r'!\[([^\]]*)\]\(([^\n)]+(?:\)[^\n)]*)?)\)',image,text)
    # The parenthesized source folder makes generic Markdown parsing fragile;
    # use the actual paper page for each original-source citation.
    text=re.sub(r'\[(`?20\d\dT\d_(?:Q1|Q2|ET)_(?:NA|AN|FN)\.md`?)\]\([^\n]+?\)',lambda m:m[1],text)
    text=text.replace('official key','source-marked key').replace('official answer','source-marked answer').replace('Official answer','Source-marked answer')
    text=text.replace('**Correct answer:**','**Source-marked answer:**')
    return text


def main():
    manifest=json.loads((ROOT/'classification/final/final-manifest.json').read_text())
    assert len(manifest)==728
    index={}
    for week in range(5,9):
        original=(INPUT/f'week{week}/priority.md').read_text()
        preamble,chosen=identities(week,original,manifest)
        out=['---',f'title: "Week {week} — Quiz 2 Essential PYQs"',f'week: {week}','status: complete','tags: [dlcv/quiz-2, dlcv/pyq]','---','',
             f'**Navigation:** [[quiz-2-study-route|Quiz 2 study route]] · [[quiz2-syllabus-weeks-5-8|Week-by-week video topics]]','',
             '**Answer provenance:** The source-marked response records the extracted paper. The worked explanation is independently derived and source conflicts are explicitly qualified. Quiz 2 is cumulative through Week 8; related prerequisites can be tested.','',rewrite(preamble).strip(),'']
        for paper,num,qid,block in chosen:
            # Agents used historical topic-bank excerpts as source context.
            # Their trailing topic tables list unrelated questions and do not
            # belong in the compact set.
            block=re.split(r'(?m)^## Topic:',block,maxsplit=1)[0]
            block=rewrite(block)
            link=f'[Open original extracted question](../sources/exam-papers/{paper}.md#question-{num})'
            block=re.sub(r'(?m)^(#{2,3} (?:Priority )?\d+[^\n]*)$',lambda m:m[1]+'\n\n'+link,block,count=1)
            out += [block.strip(),'']
        output=ROOT/f'question-bank/quiz2-week-{week}-essential.md'
        output.write_text('\n'.join(out).rstrip()+'\n')
        index[str(week)]=[{'paper':p,'question':n,'question_id':qid} for p,n,qid,_ in chosen]
        print(f'Week {week}: {len(chosen)} source-identified questions')
    (INPUT/'selection-manifest.json').write_text(json.dumps(index,indent=2)+'\n')


if __name__=='__main__':main()
