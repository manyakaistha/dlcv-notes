"""Prepare a reproducible, explicitly provisional screenshot-scoped PYQ screening.

Run with the globally installed pyq-classify-cli. The classifier makes candidate
matches; neither a keyword hit nor an absent hit proves a final week assignment.
"""
import json
from pathlib import Path
import re
import subprocess

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'classification/quiz2-screenshot'


def write(name,doc):
    (OUT/name).write_text(json.dumps(doc,indent=2,ensure_ascii=False)+'\n')


def run(*args):
    subprocess.run(['pyq-classify-cli',*map(str,args)],cwd=ROOT,check=True)


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    mapping=OUT/'syllabus-mapping.json'
    source='curriculum/quiz2-syllabus-weeks-5-8.md'
    run('catalog',*(f'{w}={source}' for w in range(5,9)),'--course','da5006','--output',mapping)
    catalog=json.loads(mapping.read_text()); topics=[]
    patterns={
       5:r'\b(?:inception|googlenet|resnet|residual network|mobilenet|efficientnet|densenet|grad.cam|fine.tun|transfer learning|saliency map)\b',
       6:r'\b(?:object detection|detector|r.cnn|region proposal|rpn|yolo|ssd|bounding box|intersection over union|segmentation|segnet|mask r.cnn)\b',
       7:r'\b(?:recurrent|rnn|lstm|gru|backpropagation through time|bptt|video understanding)\b',
       8:r'\b(?:attention|transformer|captioning|visual question answering|vqa|visual dialog|query.key.value)\b',
    }
    for week,pattern in patterns.items():
        hs=[h['id'] for h in catalog['headings'] if h['week']==week and h['title'].startswith(f'Week {week}:')]
        assert len(hs)==1,(week,hs)
        topics.append({'id':f'w{week}-screenshot','label':f'Week {week} video topics','patterns':[pattern],'heading_ids':hs})
    catalog['topics']=topics;mapping.write_text(json.dumps(catalog,indent=2)+'\n')
    manifest=json.loads((ROOT/'classification/final/final-manifest.json').read_text())
    assert len(manifest)==728
    papers={}
    for item in manifest:
        name=item['source_paper'];number=item['source_number']
        if name not in papers:
            path=ROOT/'sources/exam-papers'/f'{name}.md'
            text=path.read_text();headings=list(re.finditer(r'(?m)^### Question (\d+)\b[^\n]*$',text))
            blocks={int(h.group(1)):text[h.start():(headings[i+1].start() if i+1<len(headings) else len(text))] for i,h in enumerate(headings)}
            papers[name]={'blocks':blocks,'questions':[]}
        block=papers[name]['blocks'].get(number)
        assert block is not None and str(item['question_id']) in block,(name,number,item['question_id'])
        # Source-marked answers and distractors are not evidence that the
        # question itself tests a topic. Keep weak/image-only cases unresolved.
        block=block.split('**Correct answer:**')[0].split('**Options**')[0]
        block=re.split(r'(?m)^## (?!#)',block,maxsplit=1)[0]
        papers[name]['questions'].append({'id':str(item['question_id']),'text':block,'options':[],'assets':re.findall(r'!\[[^\]]*\]\(([^)]+)\)',block),'flags':[]})
    inputs=[{'schema_version':1,'course':'da5006','paper_id':name,'source':{'path':name+'.pdf'},'questions':doc['questions']} for name,doc in sorted(papers.items())]
    assert len(inputs)==23 and sum(len(p['questions']) for p in inputs)==728
    write('classifier-input.json',inputs)
    result=OUT/'classifier-screening.json'
    run('classify',OUT/'classifier-input.json','--mapping',mapping,'--output',result)
    run('audit',result,'--seed','42','--output',OUT/'classifier-audit.json')
    print('Screened 728 indexed occurrences from 23 papers. Review ambiguous, overlapping and image-dependent cases.')


if __name__=='__main__':main()
