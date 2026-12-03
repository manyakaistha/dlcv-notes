# /// script
# requires-python = ">=3.10"
# dependencies = ["beautifulsoup4>=4.12"]
# ///
"""Verify actual rendered practice pages and their source-question evidence."""
from collections import Counter
from html import unescape
import importlib.util
import json
from pathlib import Path
import re

from bs4 import BeautifulSoup

ROOT=Path(__file__).resolve().parents[1]
SITE=ROOT/'_site'
spec=importlib.util.spec_from_file_location('assemble',ROOT/'scripts/assemble_quiz2.py')
assemble=importlib.util.module_from_spec(spec);spec.loader.exec_module(assemble)


def main():
    manifest=json.loads((ROOT/'classification/final/final-manifest.json').read_text())
    chosen=json.loads((ROOT/'classification/quiz2-screenshot/selection-manifest.json').read_text())
    ledger=json.loads((ROOT/'classification/quiz2-screenshot/screening-ledger.json').read_text())
    assert ledger['total']==728 and sum(ledger['status_counts'].values())==728
    assert len(ledger['records'])==len({(r['paper'],r['question_id']) for r in ledger['records']})==728
    print('Screening ledger:',ledger['status_counts'])
    totals=Counter()
    for w in range(5,9):
        text=(ROOT/f'classification/quiz2-screenshot/week{w}/priority.md').read_text()
        _,records=assemble.identities(w,text,manifest)
        assert len(records)==assemble.EXPECTED[w]
        article=BeautifulSoup((SITE/f'question-bank/quiz2-week-{w}-essential.html').read_text(),'html.parser').select_one('article')
        assert article and len([a for a in article.find_all('a',href=True) if 'sources/exam-papers/da5006_' in a['href']])>=len(records)
        assert not article.find_all(string=re.compile(r'PYQs/extracted'))
        expected_works=0
        for paper,n,qid,block in records:
            source=(ROOT/'sources/exam-papers'/f'{paper}.md').read_text()
            m=re.search(r'(?ms)^### Question '+str(n)+r'\b[^\n]*\n(.*?)(?=^### Question \d+\b|^## (?!#)|\Z)',source)
            assert m,(paper,n,'source question missing')
            src=m[1]; options=set(re.findall(r'(?m)^\*\*([A-Z])\.\*\*',src)); copied=set(re.findall(r'(?m)^\*\*([A-Z])\.\*\*',block))
            assert options<=copied,(paper,n,'missing option labels',options-copied)
            # Compare answer-choice identifiers, not just visible option letters.
            option_ids=set(re.findall(r'\*Option ID:\*\s*`(\d+)`',src))
            copied_ids=set(re.findall(r'\*Option ID:\*\s*`(\d+)`',block))
            assert option_ids<=copied_ids,(paper,n,'missing option IDs',option_ids-copied_ids)
            shared = {('da5006_2025T3_Q2_NA',151):'q148_q153_context.png', ('da5006_2025T3_Q2_NA',152):'q148_q153_context.png', ('da5006_2025T2_Q2_NA',256):'da5006_2025T2_Q2_NA_fig31.png', ('da5006_2025T2_Q2_NA',269):'da5006_2025T2_Q2_NA_fig32.png', ('da5006_2025T2_Q2_NA',277):'da5006_2025T2_Q2_NA_fig33.png'}
            if (paper,n) in shared:
                assert shared[(paper,n)] in block, (paper,n,'missing shared figure')
            if (paper,n)==('da5006_2025T2_Q2_NA',277):
                assert 'Use the following values:' in block, (paper,n,'missing shared values')
            rendered=assemble.rewrite(block)
            for img in re.findall(r'!\[[^\]]*\]\((?:<)?([^\n)>]+)(?:>)?\)',rendered):
                if img.startswith('../sources/exam-papers/assets/'):
                    assert (ROOT/'question-bank'/img).resolve().is_file(),(paper,n,img)
            assert re.search(r'(?i)worked (?:answer|explanation)',block),(paper,n)
            expected_works+=1
            totals['quiz2' if '_Q2_' in paper else 'end_term']+=1
        print(f'Week {w}: {len(records)} distinct source-identified questions; {expected_works} worked explanations')
    assert sum(totals.values())==91
    # The user asked for no Week 9+ topics; the 2024 VAEs and truncated RNN
    # subquestion were explicitly excluded during source review.
    flat={(q['paper'],q['question']) for v in chosen.values() for q in v}
    assert ('da5006_2024T3_Q2_NA',157) not in flat
    assert ('da5006_2024T1_Q2_NA',167) not in flat
    assert ('da5006_2024T2_Q2_NA',132) not in flat
    print('Source exam mix:',dict(totals))
    print('PASS: original question identities, option identifiers, figure paths, explanation presence and screening ledger.')


if __name__=='__main__':main()
