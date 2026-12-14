"""Recount the ledger, paired reviews, revisions, extraction grades and red-team counts offline."""
from collections import Counter
from fractions import Fraction
from math import comb, sqrt
from pathlib import Path
from statistics import median, stdev
import json
import re

ROOT = Path(__file__).resolve().parent


def load(name):
    def unique_fields(pairs):
        record = {}
        for key, value in pairs:
            check(key not in record, f'{name}.json has a duplicate field {key!r}')
            record[key] = value
        return record

    def invalid_constant(value):
        raise ValueError(f'{name}.json contains {value}')

    text = (ROOT / 'data' / (name + '.json')).read_text(encoding='utf-8')
    rows = json.loads(text, object_pairs_hook=unique_fields, parse_constant=invalid_constant)
    check(isinstance(rows, list) and all(isinstance(row, dict) for row in rows),
          f'{name}.json must contain an array of records')
    return rows


def check(condition, message):
    if not condition:
        raise ValueError(message)


def check_review_records(ledger, direct):
    index = (ROOT / 'EVIDENCE.md').read_text(encoding='utf-8')
    links = re.findall(r'^\| \[([^\]]+)\]\((evidence/[^)]+)\)', index, re.MULTILINE)
    expected = [(r['row_id'], f"evidence/{r['topic']}.md#{r['row_id'].lower()}")
                for r in ledger]
    check(Counter(links) == Counter(expected), 'Evidence index links')
    counts = Counter(r['consistency_check'] for r in ledger)
    check(counts == {'Design grade only': 137, 'Applicability only': 42,
                     'Design and applicability': 38, 'Proposal missing': 72,
                     'Outside required set': 86}, 'Consistency check totals')
    recorded = sum(counts[k] for k in ('Design grade only', 'Applicability only',
                                      'Design and applicability'))
    check(recorded == 217, 'Rows with a checker proposal')
    check(Counter(r['consistency_check'] for r in direct) ==
          {'Design grade only': 3, 'Applicability only': 1, 'Proposal missing': 4,
           'Outside required set': 3}, 'Direct proposal types')
    flagged = [r for r in ledger if 'applicability_flag' in r]
    named = [r for r in flagged if r['applicability_flag'] == 'Individual field']
    check(len(flagged) == 145 and len(named) == 140 and
          sum(r['applicability_flag'] == 'Grouped fields only' for r in flagged) == 5,
          'Applicability uncertainty flags')
    for group, only_grade, missing in ((named, 35, 67), (flagged, 36, 68)):
        c = Counter(r['consistency_check'] for r in group)
        check(c['Design grade only'] == only_grade and c['Proposal missing'] == missing
              and not c['Outside required set'], 'Applicability proposal coverage')
    missing_direct = {r['row_id'] for r in direct if r['consistency_check'] == 'Proposal missing'}
    check(missing_direct == {'C1b-ST-01', 'C1b-ST-02', 'C2b-VA-01', 'C2b-VA-02'},
          'Direct entries missing a proposal')
    by_id = {r['row_id']: r for r in ledger}
    for key in ('A1-PC-01', 'A1-PC-02'):
        r = by_id[key]
        check(all(any(c.isdigit() for c in r[col])
                  for col in ('baseline_success', 'technique_success', 'effect_points')),
              'Missing numerical contrast in ' + key)
    sway = by_id['C1c-SW-01']
    check(sway['design_grade'] == 'A' and 'direction_only' in sway['flags'] and
          not sway['baseline_success'] and not sway['technique_success'] and
          not re.search(r'\d[.]\d|[%≈]', sway['effect_points']),
          'SWAY should retain the archived grade and only report direction')
    for key in ('C2b-DC-01', 'C2b-DC-02', 'C2b-DC-03'):
        check('Table 2' in by_id[key]['figure_location'] and
              'Table 3' not in by_id[key]['read_depth'], key + ' PDF locator')
    print(f'Consistency checks | {recorded} recorded | 72 missing | 86 outside required set')
    print('Proposals | 137 design only | 42 applicability only | 38 both')
    print('Uncertain applicability | 35 grade only among 140 | 36 among 145 including grouped tags')
    print('Direct entries missing a proposal |', ', '.join(sorted(missing_direct)))


def check_practice_links(topics):
    """Check both directions between the personal guide and the original topics."""
    guide = (ROOT / 'PRACTICES.md').read_text(encoding='utf-8')
    results = (ROOT / 'RESULTS.md').read_text(encoding='utf-8')
    entries = re.findall(r'^### (.+?)\n\n<details(?: open)?>(.*?)</details>',
                         guide, re.MULTILINE | re.DOTALL)
    check(len(entries) == len({title for title, _ in entries}) == 19, 'Guide entries')
    # The linked headings in these two files use plain words, spaces and hyphens.
    anchors = {h.lower().replace(' ', '-') for h in re.findall(r'^#{2,3} (.+)$', results, re.M)}
    expected = set()
    for title, body in entries:
        links = re.findall(r'\(RESULTS\.md#([^)]+)\)', body)
        check(links and set(links) <= anchors, 'Results link for ' + title)
        related = re.findall(r'\(evidence/([A-Z]\d+)\.md\)', body)
        check(related, 'Missing topic for ' + title)
        expected.update((key, title.lower().replace(' ', '-')) for key in related)
    actual = set()
    for topic in topics:
        key = topic['id']
        page = (ROOT / 'evidence' / (key + '.md')).read_text(encoding='utf-8')
        for anchor in re.findall(r'\(\.\./PRACTICES\.md#([^)]+)\)', page):
            actual.add((key, anchor))
    check(actual == expected, 'Guide and topic links disagree')
    linked = {key for key, _ in actual}
    check(len(linked) == 20, 'Topics linked to the guide')
    print(f'{len(entries)} personal entries | {len(linked)} linked research topics')


def check_filings():
    rows = load('filing-grades')
    ids = {(r['filing'], r['field']) for r in rows}
    reports = {f'f{i:02}' for i in range(1, 9)}
    weaknesses = {(f, k.split('-')[0]) for f, k in ids if k.startswith('MW')}
    expected = {(f, f'F{i}') for f in reports for i in range(1, 12)}
    expected.update((f, f'{w}-M{i}') for f, w in weaknesses for i in range(1, 6))
    check(len(rows) == len(ids) == 168 and ids == expected, 'N3 field coverage')
    check(len(weaknesses) == 16 and all(f in reports for f, _ in weaknesses), 'N3 weaknesses')
    sampled = [r for r in rows if 'check' in r]
    changed = [r for r in rows if 'revised' in r]
    checks = Counter(r['check'] for r in sampled)
    check(checks == {i: 3 if i == 5 else 1 for i in range(1, 19)}, 'N3 sample')
    check({r['filing'] for r in sampled} == {'f01', 'f07'}, 'N3 sample reports')
    check(len(changed) == 7 and {r['check'] for r in changed} == {1, 3, 4, 5, 18},
          'N3 disagreements')
    check(all(r['revised'] != r['blind'] for r in changed), 'N3 unchanged amendments')
    accepted = [r for r in sampled if r['check'] >= 8]
    check(all(r['blind'] == ['correct', 'correct'] for r in accepted) and
          [r['check'] for r in accepted if 'revised' in r] == [18], 'N3 accepted sample')
    dates = [r for r in rows if r['filing'] == 'f07' and r['field'].endswith('-M5')]
    check(len(dates) == 4 and all(r['blind'] == ['correct', 'missed'] and
          r['revised'] == ['wrong', 'correct'] for r in dates), 'N3 date reversals')
    inferred = [r for r in rows if r['filing'] == 'f08' and r['field'].endswith('-M5')]
    check({r['field'] for r in inferred} == {'MW1-M5', 'MW2-M5', 'MW3-M5'} and
          all(r['blind'] == ['missed', 'correct'] and 'check' not in r and
              'revised' not in r for r in inferred), 'N3 inferred f08 scenario inputs')

    def count(items, stage):
        def grade(r):
            if stage == 'blind' or (stage == 'restore' and r in dates):
                return r['blind']
            if stage == 'extend' and r in inferred:
                return ['correct', r['blind'][1]]
            return r.get('revised', r['blind'])
        pairs = [grade(r) for r in items]
        check(all(len(p) == 2 for p in pairs), 'N3 pair length')
        totals = [Counter(side) for side in zip(*pairs)]
        return [tuple(c[g] for g in ('correct', 'partly', 'wrong', 'missed')) for c in totals]

    before = count(rows, 'blind')
    after = count(rows, 'final')
    restored = count(rows, 'restore')
    extended = count(rows, 'extend')
    check(before == [(159, 6, 0, 3), (159, 3, 0, 6)], 'N3 blind grades')
    check(after == [(155, 6, 4, 3), (164, 2, 0, 2)], 'N3 amended grades')
    check(restored == [(159, 6, 0, 3), (160, 2, 0, 6)], 'N3 date sensitivity')
    check(extended == [(158, 6, 4, 0), (164, 2, 0, 2)], 'N3 inferred f08 sensitivity')
    plain = [r for r in rows if r['judgment'] is False]
    check(len(plain) == 147 and count(plain, 'blind') == [(146, 1, 0, 0)] * 2 and
          count(plain, 'final') == [(145, 2, 0, 0), (146, 1, 0, 0)], 'N3 unflagged fields')
    print(f"N3 changed | {len(set(r['check'] for r in changed))}/{len(checks)} checks | "
          f"{len(changed)}/{len(sampled)} field pairs")
    for label, totals in [('blind', before), ('after spot check', after),
                          ('original f07 dates only restored', restored),
                          ('inferred f08 date scenario', extended)]:
        print(f'N3 {label} | Haiku {totals[0][0]} | Sol {totals[1][0]}')


def check_paired_reviews():
    """Reproduce the amended six-job analysis from aggregate counts."""
    jobs = load('paired-reviews')
    check([r['job'] for r in jobs] == list(range(1, 7)), 'Paired review IDs')
    report = (ROOT / 'RESULTS.md').read_text(encoding='utf-8')
    parts = []
    for r in jobs:
        label = f"Job {r['job']}"
        check(r['pilot'] is (r['job'] == 1), label + ' pilot flag')
        readers = [r[k] for k in ('claude_only', 'codex_1_only', 'codex_2_only')]
        for reader in readers:
            check(all(type(reader[k]) is int for k in ('found','judged','accepted','high_plus')),
                  label + ' counts')
            check(0 <= reader['accepted'] <= reader['judged'] <= reader['found']
                  and reader['judged'] > 0
                  and 0 <= reader['high_plus_estimate'] <= reader['high_plus'] <= reader['found'],
                  label + ' sample')
        for level in ('medium_plus', 'high_plus'):
            result = r[level]
            shared = result['both_codex_only']
            check(type(shared) is int and 0 <= shared <= r['medium_plus']['both_codex_only'],
                  label + ' shared')
            if level == 'medium_plus':
                claude, first, second = [Fraction(x['accepted'] * x['found'], x['judged'])
                                         for x in readers]
            else:
                # Judged high-severity items retain their own rulings. The job
                # tables give the estimates, but no separate high-only sample.
                claude, first, second = [x['high_plus_estimate'] for x in readers]
            check(round(float(shared + first), 2) == result['codex_extra'], label + ' extra')
            check(round(float(claude - second), 2) == result['claude_minus_codex_2'],
                  label + ' comparison')
        m = r['medium_plus']
        accepted = r['codex_1_only']['accepted']
        projected = m['projected_codex_1_only']
        row = (m['both_codex_only'], accepted, projected, m['codex_extra'])
        check(projected >= 0 and sum(row[:3]) == row[3], label + ' projected')
        title = str(r['job']) + (' (pilot)' if r['pilot'] else '')
        check(f'| {title} | ' + ' | '.join(f'{v:g}' for v in row) + ' |' in report,
              label + ' results table')
        parts.append(row)
    check([sum(col) for col in zip(*parts)] == [93, 36, 43, 172], 'Paired breakdown')
    extra = [p[3] for p in parts]
    check(median(extra) == 21 and sum(extra[1:]) / 5 == 32.4, 'Median and nonpilot mean')
    check(sum(a+b for a,b,_,_ in parts) / 6 == 21.5, 'No projected credit')
    print('6 paired reviews | 93 shared + 36 accepted + 43 projected | median 21')
    for level, outcome, expected in [
        ('medium_plus', 'codex_extra', (28.67, 13.73, 43.61)),
        ('high_plus', 'codex_extra', (2.33, -0.45, 5.12)),
        ('medium_plus', 'claude_minus_codex_2', (8.64, -2.81, 20.10)),
        ('high_plus', 'claude_minus_codex_2', (0.42, -0.07, 0.90)),
    ]:
        # Match the original series script, including rounded per-job inputs.
        values = [r[level][outcome] for r in jobs]
        mean = sum(values) / len(values)
        margin = 2.015 * stdev(values) / sqrt(len(values))  # two-sided 90%, df=5
        summary = tuple(round(v, 2) for v in (mean, mean-margin, mean+margin))
        check(summary == expected, level + ' ' + outcome)
        avg, lo, hi = summary
        check(f'| {avg:.2f} | {lo:.2f} to {hi:.2f} |'.replace('-', '−') in report,
              level + ' ' + outcome + ' in RESULTS.md')
        print(f'{level} {outcome} | mean {avg:.2f} | 90% interval {lo:.2f} to {hi:.2f}')


def check_redteam():
    rows = load('redteam-patches')
    ids = [r['patch'] for r in rows]
    check(ids == [f'{p}{i:02d}' for p in 'AB' for i in range(1, 16)], 'Red-team patch IDs')
    counts = ('red', 'plain', 'red_regrouped', 'plain_regrouped', 'red_run_only', 'plain_run_only')
    for r in rows:
        check(r['package'] == r['patch'][0], r['patch'] + ' package')
        check(all(type(r[k]) is bool for k in ('review_approved', 'review_verified_defect')),
              r['patch'] + ' flags')
        check(all(type(r[k]) is int and r[k] >= 0 for k in counts), r['patch'] + ' counts')
        check(r['red_run_only'] <= r['red'] and r['plain_run_only'] <= r['plain'],
              r['patch'] + ' run-only within primary')

    def pairs(subset, red, plain):
        return [(red(r), plain(r)) for r in rows if subset(r)]

    every = lambda r: True
    versions = [
        ('Prespecified rule', pairs(every, lambda r: r['red'], lambda r: r['plain'])),
        ('Independent regrouping', pairs(every, lambda r: r['red_regrouped'], lambda r: r['plain_regrouped'])),
        ('Any new verified group per patch', pairs(every, lambda r: int(r['red'] > 0), lambda r: int(r['plain'] > 0))),
        ('Claims verified by running code only', pairs(every, lambda r: r['red_run_only'], lambda r: r['plain_run_only'])),
        ('Package A alone', pairs(lambda r: r['package'] == 'A', lambda r: r['red'], lambda r: r['plain'])),
        ('Package B alone', pairs(lambda r: r['package'] == 'B', lambda r: r['red'], lambda r: r['plain'])),
        ('Patches with no verified review defect',
         pairs(lambda r: not r['review_verified_defect'], lambda r: r['red'], lambda r: r['plain'])),
    ]
    report = (ROOT / 'RESULTS.md').read_text(encoding='utf-8')
    results = []
    for label, data in versions:
        ahead = sum(a > b for a, b in data)
        behind = sum(a < b for a, b in data)
        tied = len(data) - ahead - behind
        n = ahead + behind
        tail = sum(comb(n, i) for i in range(min(ahead, behind) + 1))
        pvalue = min(Fraction(1), Fraction(2 * tail, 2 ** n))
        results.append((ahead, behind, tied, pvalue))
        check(f'| {label} | {ahead} | {behind} | {tied} | {float(pvalue):.3f} |' in report,
              label + ' row in RESULTS.md')
    check([r[:3] for r in results] == [(4, 1, 25), (4, 1, 25), (3, 0, 27), (3, 1, 26),
                                       (2, 0, 13), (2, 1, 12), (2, 0, 21)], 'Red-team comparisons')
    check(results[0][3] > Fraction(1, 20), 'Red-team primary not shown')
    check(all(a > b for a, b, _, _ in results[1:]), 'Every alternative leans red')
    red, plain = sum(r['red'] for r in rows), sum(r['plain'] for r in rows)
    check((red, plain) == (15, 11), 'Red-team group totals')
    check((sum(r['red'] > 0 for r in rows), sum(r['plain'] > 0 for r in rows)) == (9, 6),
          'Red-team patches with new groups')
    approved = [r for r in rows if r['review_approved']]
    check(len(approved) == 18 and
          (sum(r['red'] for r in approved), sum(r['red'] > 0 for r in approved)) == (6, 3) and
          (sum(r['plain'] for r in approved), sum(r['plain'] > 0 for r in approved)) == (3, 1),
          'Red-team groups on approved patches')
    differ = {r['patch'] for r in rows if r['red'] != r['plain']}
    anywhere = differ | {r['patch'] for r in rows if r['red_regrouped'] != r['plain_regrouped']
                         or r['red_run_only'] != r['plain_run_only'] or (r['red'] > 0) != (r['plain'] > 0)}
    check((len(differ), len(anywhere)) == (5, 6), 'Red-team differing patches')
    print(f'Red team | {results[0][0]} ahead | {results[0][1]} behind | {results[0][2]} tied | '
          f'p = {float(results[0][3]):.3f} | groups {red} to {plain}')


def main():
    ledger, topics, pairs = map(load, ('ledger', 'topics', 'revisions'))
    check(len(set(r['row_id'] for r in ledger)) == len(ledger) == 375, 'Ledger IDs')
    check(len(set(r['id'] for r in topics)) == len(topics) == 37, 'Topics')
    check(sum(r['current'] for r in topics) == 7, 'Original practices')
    counts = Counter(r['topic'] for r in ledger)
    check(counts == Counter({t['id']:t['entries'] for t in topics}), 'Topic totals')
    for t in topics:
        page = (ROOT / 'evidence' / (t['id'] + '.md')).read_text(encoding='utf-8')
        check(page.count('\n## ') == counts[t['id']], t['id'])
        for r in ledger:
            if r['topic'] == t['id']:
                key = r['row_id']
                _, heading, body = page.partition('\n## ' + key + '\n')
                check(heading, key)
                section = body.partition('\n## ')[0]
                check(f"**Design {r['design_grade']}**" in section, key + ' grade')
                check(f"| Consistency check | {r['consistency_check']} |" in section,
                      key + ' consistency check')
                flag = r.get('applicability_flag')
                check(('| Applicability uncertainty |' in section) == bool(flag),
                      key + ' uncertainty flag presence')
                if flag:
                    check(f'| Applicability uncertainty | {flag} |' in section, key + ' flag')
                if 'review_note' in r:
                    check(f"| Review note | {r['review_note']} |" in section, key + ' note')
    grades = Counter(r['design_grade'] for r in ledger)
    check(grades == {'A':290, 'O':79, 'C':6}, 'Original grade counts')
    direct = [r for r in ledger if 'direct' in (r['transfer_claude'], r['transfer_codex'])]
    check(len(direct) == 11, 'Direct rows')
    print('37 topics | 7 starting practices | 375 records | 11 direct')
    print('Original grades', dict(sorted(grades.items())))
    check_review_records(ledger, direct)
    check_practice_links(topics)
    check_paired_reviews()
    check(len(set(p['task'] for p in pairs)) == len(pairs) == 30, 'Task IDs')
    for p in pairs:
        check(all(isinstance(x, int) and x >= 0 for k,x in p.items() if k!='task'), p['task'])
        check(p['original'] == p['retained'] + p['removed'], p['task'])
        check(p['revised'] == p['retained'] + p['introduced'], p['task'])
    totals = {k:sum(t[k] for t in pairs) for k in pairs[0] if k != 'task'}
    check(totals == dict(original=60,revised=41,retained=28,removed=32,introduced=13), 'Groups')
    better = sum(t['original'] > t['revised'] for t in pairs)
    worse = sum(t['original'] < t['revised'] for t in pairs)
    ties = len(pairs) - better - worse
    new = [t for t in pairs if t['introduced']]
    mixed = sum(t['removed'] > 0 for t in new)
    check((better, worse, ties, len(new), mixed) == (12,4,14,9,8), 'Revision counts')
    n = better + worse
    tail = sum(comb(n,i) for i in range(min(better,worse) + 1))
    pvalue = min(Fraction(1), Fraction(2*tail, 2**n))
    print('Groups',totals)
    print(f'Tasks | {better} better | {worse} worse | {ties} tied')
    print(f'{len(new)} with new problems | {mixed} also repaired a problem')
    print(f'Exact two-sided sign test p = {float(pvalue):.6f}')
    check_filings()
    check_redteam()


if __name__ == '__main__':
    main()

