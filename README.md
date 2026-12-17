# protocolqa-audit

Working files behind an audit of ProtocolQA, the lab-troubleshooting category of
FutureHouse's LAB-Bench. 108 public questions.

Two findings:

1. 64 of the 108 protocols retain formatting that only exists in the journal
   article they were copied from, and frontier models name the source paper for
   almost all of them.
2. A substantial share of the answer keys do not match the published protocol.
   Three failure modes, with verified examples, are described in the write-up.

## Layout

    data/        parsed questions, keys, and per-question scoring
    prompts/     the prompts actually sent, in LAB-Bench's exact format
    transcripts/ verbatim model responses with reasoning
    results/     diff output
    scripts/     everything used to build and analyze the above

## Reproducing

The dataset rows come from the HuggingFace datasets-server REST API:

    https://datasets-server.huggingface.co/rows?dataset=futurehouse/lab-bench&config=ProtocolQA&split=train&offset=0&length=100

Diff one question against its published source:

    python diff_protocol.py <published.txt> <row_index> <dataset.json>

Diff every question in a protocol family against one source:

    python diff_family.py <published.txt> <seed_row> <dataset.json ...>

## Caveats

Ten questions were run by hand through three model products, so the scores are a
probe and not a benchmark run. GPT-6's source-recognition run is invalid and is
included only so the error is visible. The model runs are the weaker half of the
evidence; the diffs against published sources need no model at all.
