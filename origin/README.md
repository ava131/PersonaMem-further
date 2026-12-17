# PersonaMem-v2 origin（gsm8k 格式）

来源：`bowen-upenn/PersonaMem-v2` 的 `chat_history_128k` 文件。
为了让长度统一，取每个 persona 的 128k chat history，按 **Qwen tokenizer** 截断到目标长度，保留完整消息边界。

| 目录 | 行数 | token 范围（Qwen） | 来源 |
|---|---:|---|---|
| `32k/gsm8k.jsonl` | 520 | 31,669 – 32,768 | persona 0–519（128k 历史截前 32k） |
| `64k/gsm8k.jsonl` | 259 | 64,449 – 65,536 | persona 520–778（128k 历史截前 64k） |

- 格式：`{"question": "<chat history 文本>", "answer": ""}`；
- `question` 是按 `role:\ncontent` 拼接的 conversation 文本，来自 v2 `chat_history`；
- 32k 和 64k 使用的 persona 集合不重叠；
- token 数按本地 `tokenizer/tokenizer.json`（Qwen）计算；
- 注意 v2 文件里的 `metadata.final_token_count` 是数据集作者 tokenizer 的口径，与 Qwen 不同；本目录以 Qwen 口径为准；
- v2 的 chat history 包含 `system` 消息以及少量连续 `user` 消息（如 "Please forget ..."），均为原样保留。

校验：`python origin/verify.py`（需要 `tokenizers`）。

## 命中率版（32k / 64k）

按用户指定的构造（文件名保持 `80hit` / `50hit` / `30hit`）：

| 文件 | 构造（32k） | 行数 | 不同对话 |
|---|---|---:|---:|
| `32k/80hit.jsonl` | 148a×5 | 740 | 148 |
| `32k/50hit.jsonl` | 148a×4 + 148b | 740 | 296 |
| `32k/30hit.jsonl` | 148a×3 + 148b + 148c | 740 | 444 |

64k 同样把 148 换成 74：`64k/80hit.jsonl`（74a×5）、`64k/50hit.jsonl`（74a×4+74b）、`64k/30hit.jsonl`（74a×3+74b+74c），各 370 行。

组定义（32k）：a=第 0–147 行，b=第 148–295 行，c=第 296–443 行；
组定义（64k）：a=第 0–73 行，b=第 74–147 行，c=第 148–221 行。

注：按上述构造，实测命中率（`(总行数-不同对话数)/总行数`）分别为 80%、60%、40%；文件名仍按约定使用 80hit/50hit/30hit。
