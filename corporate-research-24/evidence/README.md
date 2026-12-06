正本JSONL。1行1オブジェクト。必須キーは `config/record_contracts.json`。IDは全体で一意、S-/R-/C-/M-/H-/V-/X-等の接頭辞を使用。参照は出典IDと頁/節を記録。データなしのファイルは空のまま（例示を事実として混ぜない）。

v1.1: ID は `<S|R|C|M|H|V|X|K>-<名前空間>-<連番>`（docs/04 v1.1追補）。追記は `tools/merge_inbox.py` 経由のみ。`counterexamples.jsonl` は `shared/` に置く。
