# 修正記録（最終監査）｜TOYOTA_TSUSHO｜general

修正タスク TOYOTA_TSUSHO-general-W7FIX3（opus/high）・2026-12-06。対象の監査記録：audit/reviews/final_general.md（FINAL-general-W7）。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs | status |
|---|---|---|---|---|---|
| AUD-FIN-GEN-07 | minor | 反例K-TOYOTA_TSUSHO-GR-01について、本文は「統合報告（ALL-general-W7）へ還元した（status returned）」と書き、反例台帳の現在の状態（revalidated）と独立判定を示していなかった。 | 仮説・検証・反例 > 反例：「status returned」を「この時点の状態はreturned」と時点を明記し、その後ALL-general-W7がV-ALL-G-003（mixed）で再検証して現在の状態がrevalidatedであること、訂正後の現在の独立判定V-ALL-GF-001（H-XG-04、mixed：変数不足の判定を維持）とV-ALL-GF-002（後継版H-KEPCO-GR-02、inconclusive：比の予測は判別力が低い）を併記した。反例は変数不足としては独立に確認されたが、後継版の回復年数規則の支持証拠ではないと限定した。あわせて2行目の状態表記を更新し、AUTO-SOURCESブロックを削除した（統括が再生成）。 | K-TOYOTA_TSUSHO-GR-01、V-ALL-G-003、V-ALL-GF-001、V-ALL-GF-002、C-TOYOTA_TSUSHO-GF-001 | fixed |
