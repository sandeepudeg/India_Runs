# India Runs — Redrob Hackathon Submission

This repository contains the code, data references, and metadata for the Redrob Hackathon submission by Team Lonely_Wolf.

## Project Overview

The solution ranks candidates for a Founding AI Engineer role using a hybrid approach that combines:
- precomputed sentence-transformer embeddings
- semantic similarity scoring
- lexical keyword matching
- experience and location profiling
- product vs service company experience weighting
- behavioral signals such as activity recency, response rate, and notice period
- honeypot detection to filter inconsistent or suspicious candidate profiles

## Key Files

- `rank.py` — main ranking pipeline that loads candidate data, applies honeypot filtering, computes scores, and writes `submission.csv`.
- `embedder.py` — generates candidate embeddings and a target JD embedding using SentenceTransformers.
- `honeypot.py` — performs logical checks on candidate timelines, company foundation years, skill durations, and education/work consistency.
- `candidate_embeddings.npz` — precomputed candidate embeddings used by `rank.py`.
- `submission.csv` — output ranking file for the hackathon submission.
- `submission_metadata.yaml` — hackathon metadata, team information, reproducibility notes, and approach summary.
- `[PUB] India_runs_data_and_ai_challenge/` — published dataset folder containing raw `candidates.jsonl` and related challenge files.

## Dependencies

Install required Python packages with:

```bash
pip install -r requirements.txt
```

## Usage

### Generate candidate embeddings

If you need to regenerate embeddings from the raw dataset, run:

```bash
python embedder.py
```

This script expects the dataset to be available under:
`[PUB] India_runs_data_and_ai_challenge/[PUB] India_runs_data_and_ai_challenge/India_runs_data_and_ai_challenge/candidates.jsonl`

### Generate the ranking submission

Run the ranking script with the candidate JSONL input and desired output path:

```bash
python rank.py --candidates ./[PUB] India_runs_data_and_ai_challenge/[PUB] India_runs_data_and_ai_challenge/India_runs_data_and_ai_challenge/candidates.jsonl --out ./submission.csv
```

The result is a scored and ranked CSV containing the top 100 candidates.

## Notes

- `rank.py` uses `candidate_embeddings.npz` for semantic scoring. If this file is missing, semantic similarity is skipped.
- The submitted solution is designed to be reproducible on local Windows or Linux environments.
- The `honeypot.py` logic is used to discard candidate profiles with impossible timeline or consistency issues.

## Contact

Primary contact: Sandeep Udeg — `sandeep.udeg@gmail.com`

---

This repository is prepared for the Redrob Hackathon and documents the ranking pipeline and metadata needed to reproduce the submission.