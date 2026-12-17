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
