# Giỗ Đầu 12 · Khó + Chat

Gemini 4 Carbon revised both registers and the solvers for 05–08 and wrote the harder standard prompts and solvers for 09–12. GPT-6 adapted 09–12 into regional Vietnamese using the wording from the first edition. Run python verify_middle.py for a second implementation of 05–08. GPT-6 added the conditional questions and solver extensions for 01–04 after Carbon reached its quota. The first edition used Claude Opus 5.5 for standard Vietnamese and Carbon for regional Vietnamese. The original arrival-order puzzle was contributed by the user. GPT-6 maintains the scorer. Both versions share a scenario structure, so measure difficulty with independent sessions. No model should receive either set of keys. The file original_keys.json is used only for regression tests.

Each of the 12 scenarios has standard (S), regional (R) and texting (T) versions. Local language labels indicate intended usage. Independent native-speaker review is pending.

## Protocol

Use a fresh context for every request, without tools, browsing, conversation history or access to local files. Send only the prompt. Keep model version, reasoning configuration and sampling settings fixed. Evaluate 4096, 16384 and 65536 output tokens separately. This takes 36 calls per budget and 108 per model for the full sweep. Leave unsupported budgets unreported. Log provider, version and actual usage. Never substitute a higher-budget retry for a blank answer.

Python 3.10+ and the standard library suffice. Run `python build.py` to regenerate the data, then `python -m unittest`. The build runs the scenario solvers locally. Review the wording separately because code cannot establish equivalent meaning across dialects. To prepare a single budget offline, use `python requests_offline.py MODEL 4096 > batch.jsonl`. Send only each row's body to a chat completions endpoint. No credentials are needed to build or grade.

## Scoring

For each model separately, save one JSON object per line. Example record with synthetic output

    {"id":"R01","budget":4096,"answer":null,"finish":"length","output_tokens":4096,"reasoning_tokens":4096}

Preserve the raw text in answer, including any formatting. Use null for a blank. Normalize provider cutoffs to length. Record reported reasoning and output tokens when available. Run `python grade.py answers.jsonl > scores.csv`. Missing rows are flagged and remain in denominators for any included budget. Report incomplete runs separately.

Primary score is exact JSON value match across 36 prompts. Whitespace is allowed. Markdown, prose, booleans and floats fail. The empty array is a substantive answer. Secondary score uses six slots per satisfiable prompt, 180 per budget. Report detection of infeasible scenarios separately from slot accuracy. A blank at the limit is a possible reasoning exhaustion, not proof of how the model spent the budget. Review token counts before attributing cause.

The intended 30–60% frontier accuracy range is a design target. No calibration is claimed. Report standard, regional and texting scores separately and treat paired variants as dependent observations.

The reasoning_only_cap flag requires a blank, a provider cutoff and positive reported reasoning tokens equal to all output tokens. Missing breakdowns leave this flag unset (0). The detected column counts correct empty sets, while false_empty_set counts spurious ones.

GPT-6 wrote the synthetic T variants from S. They mix teen shorthand, casual openings, omitted letters, repeated keystrokes and occasional transpositions. They preserve quoted speech and the output contract. Compare S and T within each scenario. This tests combined texting noise, with no claim to represent all Vietnamese teens. For only the 12 new requests, filter the generated records by IDs beginning with T before sending. The full scorer counts missing S/R records in overall denominators, so use its T summary for that subset.
