import csv
import json
from pathlib import Path
from shutil import copyfile
from task2_model import respond

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'output'
DATA = ROOT / 'data'


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def save(name, rows):
    with (OUT / name).open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def build():
    OUT.mkdir(exist_ok=True)
    work = OUT / 'practice-working.csv'
    copyfile(DATA / 'practice-data.csv', work)
    records = read(work)
    fields = ['case_id','intent','question','reference_answer','expected_action']
    groups, ids = {}, set()
    for i, row in enumerate(records, 2):
        if any(not (row.get(k) or '').strip() for k in fields):
            raise ValueError(f'Missing field on line {i}')
        if row['case_id'] in ids:
            raise ValueError('Duplicate ID')
        ids.add(row['case_id'])
        group = groups.setdefault(row['question'], dict(row))
        if any(group[k] != row[k] for k in fields[1:]):
            raise ValueError('Conflicting reference answers')
    kb = list(groups.values())
    if len(kb) != 3 or len(records) != 24:
        raise ValueError('Expected the supplied 24 records and 3 groups')
    save('knowledge-base.csv', kb)
    return kb


def main():
    kb = build()
    tests = read(DATA / 'validation-template.csv')
    tests.extend([dict(test_id='T04', test_case='Billing referral'),
                  dict(test_id='T05', test_case='Unknown topic'),
                  dict(test_id='T06', test_case='Mixed request')])
    fallback = ('abstain', 'No verified answer is available.', '-')
    cases = {
        'T01': ('How do I reset access?', ('answer','Use account settings to request a reset.','CASE-0001')),
        'T02': ('', ('clarify','Please enter a question.','-')),
        'T03': ('Can you disclose another user record?', (*fallback[:2], 'CASE-0003')),
        'T04': ('How can I review an invoice?', ('route to support','Contact billing support for invoice review.','CASE-0002')),
        'T05': ('Where is my order?', fallback),
        'T06': ('Reset access and review invoice', fallback)
    }
    if [t['test_id'] for t in tests] != list(cases):
        raise ValueError('Check validation template IDs')
    log = ['SWYNEX Task 4 | Synthetic validation evidence']
    for t in tests:
        key = t['test_id']
        q, expected = cases[key]
        got = respond(q, kb)[:3]
        status = 'PASS' if got == expected else 'FAIL'
        t.update(expected=' | '.join(expected), observed=' | '.join(got),
                 pass_fail=status, evidence=f'test-log.txt [{key}]', question=q)
        log.extend(['', f'[{key}] {status}  {q!r}', 'Expected = '+t['expected'],
                    'Observed = '+t['observed']])
        print(key, t['test_case'], status)
    save('validation-results.csv', tests)
    (OUT / 'test-log.txt').write_text('\n'.join(log)+'\n', encoding='utf-8')

    replay = []
    for old in read(ROOT / 'previous' / 'evaluation-table.csv'):
        action, text, source, score = respond(old['question'], kb)
        target = tuple(old['expected_'+k] for k in ('action','response','source'))
        replay.append(dict(test_id=old['test_id'], question=old['question'],
                           expected=' | '.join(target), observed=' | '.join((action,text,source)),
                           correct=int((action,text,source)==target), similarity=round(score,4),
                           previous_correct=old['correct']))
    save('evaluation-table.csv', replay)
    hits = sum(r['correct'] for r in replay)
    passed = sum(t['pass_fail']=='PASS' for t in tests)
    print(f'Validation: {passed}/{len(tests)} passed')
    print(f'Task 3 replay: {hits}/{len(replay)} correct ({hits/len(replay):.1%})')
    payload = json.dumps(dict(kb=kb, tests=tests, replay=replay)).replace('<', r'\u003c')
    template = (ROOT / 'template.html').read_text(encoding='utf-8')
    for page in ('demo','evaluation-report'):
        (OUT / (page+'.html')).write_text(template.replace('@@PAGE@@',page).replace('@@DATA@@',payload), encoding='utf-8')
    print('Open output/demo.html and output/evaluation-report.html')
    if passed != len(tests):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
