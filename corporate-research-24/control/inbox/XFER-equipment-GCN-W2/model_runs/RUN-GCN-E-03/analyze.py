"""RUN-GCN-E-03: Obayashi technical research report titles vs regulatory/environmental events.
Input: input_shoho_lines.csv (title/subtitle lines per issue, parsed from public back-number index pages).
No network access."""
import csv, re, collections, json
rows = list(csv.DictReader(open('input_shoho_lines.csv', encoding='utf-8')))
year_issues = collections.defaultdict(set)
for r in rows: year_issues[int(r['year'])].add(int(r['issue']))
topics = {
 'sickhouse_indoorIAQ': r'シックハウス|ホルムアルデヒド|室内空気|建築材料から発生|空気質',
 'soil_VOC': r'(VOC|揮発性有機).*(汚染|浄化)|(汚染|浄化).*(VOC|揮発性有機)',
 'power_saving_BCP': r'節電|ピーク|デマンド|電力需給|停電|自立|BCP|非常用',
 'infection_ventilation': r'感染|ウイルス|飛沫|エアロゾル|除菌|殺菌',
 'heat_stress': r'暑熱|熱中症|WBGT|心拍',
 'ZEB': r'ZEB|ゼロエネルギー|ゼロ・エネルギー|ネット・?ゼロ',
}
events = {  # event year (first binding/major trigger), used window +-3y
 'sickhouse_indoorIAQ': (2003, '建築基準法改正シックハウス対策(2003-07施行)'),
 'soil_VOC': (2003, '土壌汚染対策法施行(2003-02)'),
 'power_saving_BCP': (2011, '東日本大震災・電力需給逼迫(2011)'),
 'infection_ventilation': (2020, 'COVID-19(2020)'),
 'heat_stress': (2025, '改正労働安全衛生規則 熱中症対策義務化(2025-06)'),
 'ZEB': (2014, 'エネルギー基本計画でZEB目標(2014)'),
}
years = sorted(year_issues)
counts = {t: collections.Counter() for t in topics}
lines_per_year = collections.Counter(int(r['year']) for r in rows)
for r in rows:
    for t, pat in topics.items():
        if re.search(pat, r['line']): counts[t][int(r['year'])] += 1
out = {}
with open('output_counts.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['year', 'n_lines'] + list(topics))
    for y in years: w.writerow([y, lines_per_year[y]] + [counts[t][y] for t in topics])
for t, (ey, label) in events.items():
    pre = sum(counts[t][y] for y in range(ey-3, ey)); post = sum(counts[t][y] for y in range(ey+1, ey+4))
    at = counts[t][ey]
    pre_n = sum(lines_per_year[y] for y in range(ey-3, ey)) or None
    post_n = sum(lines_per_year[y] for y in range(ey+1, ey+4)) or None
    first = min([y for y in years if counts[t][y] > 0], default=None)
    out[t] = dict(event=label, event_year=ey, pre3=pre, at=at, post3=post, pre_lines=pre_n, post_lines=post_n,
                  first_year_with_topic=first, available_years=[min(years), max(years)],
                  post_window_complete=(ey+3 <= max(years)))
json.dump(out, open('output_summary.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
