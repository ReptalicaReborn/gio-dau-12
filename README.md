# Giỗ Đầu 12 · Khó + Chat

How well does a model reason in Vietnamese when the same problem arrives as a formal question, a regional conversation or a text from a friend?

Twelve scenarios, three versions each. Topics include family relationships, lunar calendars, money, conflicting testimony, counterfactuals and ambiguous regional vocabulary.

## Run a blind evaluation

**[Download the 36 questions only](questions/prompts.zip?raw=true)** · [Plain text](questions/prompts.txt) · [JSONL](questions/prompts.jsonl)

Give the model only the contents of one prompt file per fresh session. Keep the ID separately for scoring. The repository contains answers, so keep it outside the model's workspace. Disable tools, search and memory. Record the model version, sampling settings, token limit, raw reply and finish reason. A single chat with all 36 prompts can leak answers across versions.

## 16K pilot

| Model | Standard | Regional | Texting | Exact | Subquestions | Blank at limit |
|---|---:|---:|---:|---:|---:|---:|
| Gemini Helium | 11/12 | 10/12 | 11/12 | 32/36 | 161/180 | 3 |
| Mistral 5 Nano | 5/12 | 7/12 | 9/12 | 21/36 | 106/180 | 14 |
| GPT-6 Luna | 6/12 | 6/12 | 6/12 | 18/36 | 122/180 | 0 |
| VAI-1.3.3 | 0/12 | 1/12 | 0/12 | 1/36 | 9/180 | 34 |

Each model received the same 36 prompts in isolated calls with a 16,384-token limit. Helium used OpenRouter Google AI Studio Flex ($1.4263), Mistral 5 Nano used the OpenRouter `mistral/zdr` endpoint ($0.0690, run 2026-12-20), Luna used OpenCode Go (subscription), and VAI used Viettel with reasoning enabled, temperature 0 and frequency penalty 0 (estimated 2,123 ₫ at 1,800 ₫ per million input and 3,550 ₫ per million output tokens). Other sampling settings used provider defaults. A zero in the cost column for Luna or VAI means no OpenRouter charge.

Exact scoring requires the entire JSON array. Ten solvable scenarios contribute six subquestions per version. Two deliberately inconsistent scenarios require an empty array and count toward exact accuracy only. A blank earns zero. The 36 prompts represent 12 related groups. The pilot uses one sample per prompt and synthetic language variants awaiting native-speaker review. Public exposure may affect future scores.

[Results by prompt](results/scores.csv) · [Summary](results/summary.csv) · [Protocol and author credits](benchmark/README.md)

## Reproduce offline

Python 3.10+ with the standard library is sufficient. From the repository root run

```sh
python3 report.py
cd benchmark
python3 build.py
python3 verify_middle.py
python3 -m unittest
python3 preview.py
```

Open `results/index.html` locally to review responses or `benchmark/index.html` to compare wording with collapsible answers. The four results JSONL files contain final answers and usage metadata only.

## Score another model

Save one JSON object per line, following the schema in [the protocol](benchmark/README.md). Run from the repository root

```sh
python3 benchmark/grade.py answers.jsonl > graded.csv
```

The scorer supports 4,096, 16,384 and 65,536 output tokens. Only the middle budget has pilot results. For wording issues, include the prompt ID, regional context and whether the change affects the answer.
