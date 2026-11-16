# PersonaMem-v3：单条 128k 请求

一条 **131,072 tokens（128k）** 的请求，来自 PersonaMem-v3。

- 来源 persona：**73**（`chatbot + ai_studio` 完整正文 290,558 tokens）
- 正文按 token 精确截到 **131,072**，decode 后重编码仍是 131,072，无坏字符
- 没有做句界对齐（正好切在 128k 处）

## 文件

| 文件 | 说明 |
|---|---|
| `gsm8k.jsonl` | 1 行，`{"question": 正文, "answer": ""}` |
| `longbenchv2.jsonl` | 1 行，`context`=正文，其余为空占位 |
| `requests.meta.jsonl` | `pos / persona_id / full_tokens / cut_tokens` |

## 注意

- 这是缓存/长上下文性能测试数据，`answer`、`question`、选项为空占位；
- token 数用 Qwen tokenizer 统计，不含 system prompt 与 chat template。
