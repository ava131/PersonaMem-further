# PersonaMem-v2 final（230 条，与 TV final 同排布）

用 `origin/32k`（520 条）和 `origin/64k`（259 条）的独立 gsm8k 数据，套用 TV `final/32k` 的三档 slot 序列（slot k -> origin 第 k 条）。行数、不同对话数、命中率、间隔完全沿用 TV final。

| 目录 | 行数 | 不同对话 | 命中率 | 间隔均值 / 中位 |
|---|---:|---:|---:|---:|
| `32k_230/80hitrate25mean_230` | 230 | 48 | 79.13% | 25.99 / 23 |
| `32k_230/50hitrate20mean_230` | 230 | 115 | 50.00% | 17.96 / 20 |
| `32k_230/30hitrate20mean_230` | 230 | 161 | 30.00% | 19.70 / 21 |
| `64k_230/80hitrate25mean_230` | 230 | 48 | 79.13% | 25.99 / 23 |
| `64k_230/50hitrate20mean_230` | 230 | 115 | 50.00% | 17.96 / 20 |
| `64k_230/30hitrate20mean_230` | 230 | 161 | 30.00% | 19.70 / 21 |

每个目录包含 `gsm8k.jsonl` 和 `requests.meta.jsonl`（pos、slot、origin_index）。

长度：沿用 origin 的 Qwen3-32B tokenizer 口径，32k 约 32,069–32,767，64k 约 64,539–65,536（另 Qwen3.8-27B：32k 33.2–34.2k，64k 65.1–68.2k）。
