"""Expose the full 728-question screening without overstating its confidence."""
import collections
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DIR=ROOT/'classification/quiz2-screenshot'


def main():
    manifest=json.loads((ROOT/'classification/final/final-manifest.json').read_text())
    screening=json.loads((DIR/'classifier-screening.json').read_text())['records']
    selected=json.loads((DIR/'selection-manifest.json').read_text())
    meta={(r['source_paper'],str(r['question_id'])):r for r in manifest}
    chosen={(q['paper'],str(q['question_id'])):int(w) for w,items in selected.items() for q in items}
    # Merge independent screening hints, but keep every unselected match
    # explicitly provisional: the weekly reviewer ledgers use heuristics too.
    hints=collections.defaultdict(set)
    for week in range(5,9):
        doc=json.loads((DIR/f'week{week}/classification.json').read_text())
        entries=doc.get('entries',doc.get('questions',doc.get('records',[])))
        assert len(entries)==728,(week,len(entries))
        for row in entries:
            if row['status']!='included':continue
            paper=row['paper'].removesuffix('.md')
            number=int(row['question'])
            matches=[r for r in manifest if r['source_paper']==paper and int(r['source_number'])==number]
            assert len(matches)==1,(paper,number)
            hints[(paper,str(matches[0]['question_id']))].add(week)
    assert len(meta)==len(screening)==728
    groups=collections.defaultdict(list);unassigned=[]
    ledger=[]
    for r in screening:
        key=(r['paper_id'],r['question_id']); original=meta[key]
        if key in chosen:
            week=chosen[key];status='selected';groups[week].append((original,status))
        elif r['weeks'] or hints[key]:
            week=None;status='candidate_needs_review'
            for w in sorted(set(r['weeks']) | hints[key]):
                if w in range(5,9):groups[w].append((original,status))
        else:
            week=None;status='unassigned';unassigned.append(original)
        ledger.append({'paper':key[0],'question_id':key[1],'number':original['source_number'],'exam_type':original['exam_type'],'selected_week':week,'candidate_weeks':sorted(set(r['weeks']) | hints[key]),'status':status,'visual_review':r['visual_review']})
    assert len(ledger)==len(meta) and len(chosen)==sum(map(len,selected.values()))
    (DIR/'screening-ledger.json').write_text(json.dumps({'total':728,'status_counts':dict(collections.Counter(r['status'] for r in ledger)),'records':ledger},indent=2)+'\n')
    lines=['---','title: "Quiz 2 — PYQ Screening and Review Ledger"','status: provisional','tags: [dlcv/quiz-2, dlcv/classification]','---','','# Quiz 2 — PYQ Screening and Review Ledger','',
      '**Navigation:** [[quiz-2-study-route|Quiz 2 practice sets]] · [[quiz2-syllabus-weeks-5-8|Video-topic scope]]','',
      'All 728 indexed question occurrences from the 23 extracted papers are accounted for. The selected practice questions have been checked against the source; other week matches below are **unverified screening candidates**, not confirmed classifications. The candidate list combines keyword matches and earlier reviewer screening. These can match the wrong sense, miss visual/shared context, or flag more than one week. Later exams can contain earlier concepts. An unmatched question is unassigned, not proof that it belongs after Week 8.','',
      f'**Counts:** {len(chosen)} selected occurrences; {sum(x["status"]=="candidate_needs_review" for x in ledger)} other occurrences have candidate week matches; {len(unassigned)} have no screening match. A candidate with multiple matches appears in each relevant section but counts once in this total.','']
    for week in range(5,9):
        lines += [f'## Week {week} — selected and candidate questions','',f'[[quiz2-week-{week}-essential|Open the worked practice set]]','', '| Question | State | Exam |','| :--- | :--- | :--- |']
        for item,status in sorted(groups[week],key=lambda t:(t[0]['source_paper'],t[0]['source_number'])):
            paper=item['source_paper'];n=item['source_number'];label=f'{paper} Q{n}'
            lines.append(f'| [{label}](../sources/exam-papers/{paper}.md#question-{n}) | {"Selected" if status=="selected" else "Candidate — review needed"} | {item["exam_type"]} |')
        lines.append('')
    lines += ['## No screenshot-topic keyword match','', 'These occurrences include earlier-week material and items that require semantic or visual review. They remain available in their extracted papers.','', '| Question | Exam |','| :--- | :--- |']
    for r in sorted(unassigned,key=lambda x:(x['source_paper'],x['source_number'])):
        p=r['source_paper'];n=r['source_number'];lines.append(f'| [{p} Q{n}](../sources/exam-papers/{p}.md#question-{n}) | {r["exam_type"]} |')
    (ROOT/'curriculum/quiz2-classification-review.md').write_text('\n'.join(lines)+'\n')
    print('Classification ledger:',dict(collections.Counter(r['status'] for r in ledger)))


if __name__=='__main__':main()
