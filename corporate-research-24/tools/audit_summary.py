"""Coordinator-only: build the per-layer summary of the independent audit of the 24 individual reports.

Writes audit/reviews/<layer>_individual_audit.md from the audit ledger (audit/reviews, audit/findings, audit/issues.csv,
control/merge_log.jsonl): per company the audit task and verdict, issue counts, fix task, re-check verdict and open
issues; layer totals; and the issues still open (minor issues left under the resource rule, plan §5f).
A hand-written coordinator note can be passed with --note <file> and is placed after the tables.
Usage: python3 tools/audit_summary.py general|equipment [--note path]
"""
from pathlib import Path
import collections, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, csvrows
from append_audit_status import writer_of, verdict

ORDER = ['TEPCO', 'KEPCO', 'CHUBU', 'JPOWER', 'SOJITZ', 'MARUBENI', 'KANEMATSU', 'TOYOTA_TSUSHO', 'SUMITOMO_CORP',
         'ITOCHU', 'MISI', 'TOBU_REAL_ESTATE', 'MEC', 'MJD', 'SHIMIZU', 'KAJIMA', 'TAISEI', 'OBAYASHI', 'TAKENAKA',
         'TAKASAGO', 'SHINRYO', 'SANKI', 'KANDENKO', 'EXEO']


def main():
    layer = sys.argv[1]
    note = None
    if '--note' in sys.argv:
        note = Path(sys.argv[sys.argv.index('--note') + 1]).read_text(encoding='utf-8').strip()
    issues = csvrows('audit/issues.csv')
    rows, tot, open_all = [], collections.Counter(), []
    for cid in ORDER:
        rid = f'{layer}_{cid}'
        a_p = ROOT / f'audit/reviews/{rid}.md'
        if not a_p.is_file():
            rows.append(f'| {cid} | （未監査） | — | — | — | — | — | — | — |')
            continue
        own = {f'{cid}-{layer}-W5', f'{cid}-{layer}-W7FIX', f'{cid}-{layer}-W7FIX2', f'{cid}-{layer}-W7FIX3'}
        iss = [r for r in issues if r['owner'] in own]
        c = collections.Counter(r['severity'] for r in iss)
        tot.update((r['severity'], r['status']) for r in iss)
        op = [r for r in iss if r['status'] == 'open']
        open_all += [(cid, r) for r in op]
        f_p, r_p = ROOT / f'audit/findings/{rid}_fixlog.md', ROOT / f'audit/reviews/{rid}_recheck.md'
        r2_p, r3_p = ROOT / f'audit/reviews/{rid}_recheck2.md', ROOT / f'audit/reviews/{rid}_recheck3.md'
        rows.append('| {} | {} | {} | {} | {} | {} | {} | {} | {} |'.format(
            cid, writer_of(f'audit/reviews/{rid}.md') or '（不明）', verdict(a_p),
            f"critical {c['critical']}・major {c['major']}・minor {c['minor']}",
            writer_of(f'audit/findings/{rid}_fixlog.md') if f_p.is_file() else '（起動せず）',
            f"{writer_of(f'audit/reviews/{rid}_recheck.md')}：{verdict(r_p)}" if r_p.is_file() else '—',
            f"{writer_of(f'audit/findings/{rid}_fixlog2.md')} → {writer_of(f'audit/reviews/{rid}_recheck2.md')}：{verdict(r2_p)}" if r2_p.is_file() else '—',
            f"{writer_of(f'audit/findings/{rid}_fixlog3.md')} → {writer_of(f'audit/reviews/{rid}_recheck3.md')}：{verdict(r3_p)}" if r3_p.is_file() else '—',
            '、'.join(f"{r['id']}（{r['severity']}）" for r in op) or 'なし'))
    sts = sorted({s for _, s in tot})
    L = [f'# AUDIT-{layer}-individual', '',
         f'状態：統括による集計（tools/audit_summary.py が監査台帳から生成）。対象：reports/{layer}/01〜24。',
         '', '監査は報告書の作成者と別の担当（Opus・高推論）が行い、critical／major の指摘、または独立検証（W6V）から回付された反例がある報告書だけ修正担当を起動した。修正後は別の担当が再検証した。minor だけの指摘は資源規則（control/plan.md §5f）により未修正のまま、各報告書末尾の「独立監査の状況」に開示している。',
         '', '## 企業別の監査・修正・再検証', '',
         '| 企業 | 独立監査 | 判定 | 指摘（重大度） | 修正 | 再検証：判定 | 後継版確認の修正 → 再検証：判定 | 最終監査の修正 → 再検証：判定 | 未解決の指摘 |', '|---|---|---|---|---|---|---|---|---|'] + rows
    L += ['', f'後継版確認（W7S）：報告の執筆後に改訂された仮説の旧版を引用している箇所を、独立担当が報告ごとに確認した。集約は `shared/models/{layer}_successor_check.md`、各報告への注記は「仮説・検証・反例」節の末尾にある。結論に影響する対は修正し（W7FIX2）、その修正を別担当が再検証した（上表の後継版確認の列）。']
    fin = ROOT / f'audit/reviews/final_{layer}.md'
    if fin.is_file():
        L += ['', f'最終独立監査（{writer_of(f"audit/reviews/final_{layer}.md") or "（不明）"}、判定 {verdict(fin)}、記録 `audit/reviews/final_{layer}.md`）：48＋2 本の整合、原資料の再照合、記録、修正履歴、開示、倫理を層ごとに監査した。指摘（AUD-FIN-*）のうち修正したものは、別担当が再検証した（W7FIX3、上表の最終監査の列）。']
    L += ['', '## 指摘の集計（重大度×状態）', '', '| 重大度 | ' + ' | '.join(sts) + ' |', '|---|' + '---|' * len(sts)]
    for s in ['critical', 'major', 'minor']:
        L.append(f'| {s} | ' + ' | '.join(str(tot[(s, st)]) for st in sts) + ' |')
    L += ['', f'## 未解決の指摘（{len(open_all)}件）', '']
    L += [f"- {cid}｜{r['id']}（{r['severity']}）：{r['finding'][:160]}" for cid, r in open_all] or ['- なし']
    if note:
        L += ['', '## 統括の所見', '', note]
    out = ROOT / f'audit/reviews/{layer}_individual_audit.md'
    out.write_text('\n'.join(L) + '\n', encoding='utf-8')
    print(out.relative_to(ROOT), dict(tot))


if __name__ == '__main__':
    main()
