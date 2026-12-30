# CampusDesk
A help desk that answers hackathon questions from an event FAQ. Tracks: Applied AI and AI Engineering.

## Setup
    pip install -r requirements.txt
    cp .env.example .env          # add your API key
    python pipeline.py            # upload and estimate
    python pipeline.py ID --run   # adapt and index; put ID in .env as DATASET_ID
    python evaluate.py
    streamlit run app.py

## How Adaption is used
| Feature | Job in this app | Why |
|---|---|---|
| Adaptive Data | Adapts the FAQ rows | Improves the data before use |
| Dataset index + `file_search` | Retrieves the relevant rows | Answers come from event facts, not model memory |
| Responses API (`qwen3.5-397b`) | Writes the answer | One SDK for data and inference |

## Results
From `python evaluate.py` (saved in `data/results.csv`, 6 keyword-checked questions):

| Mode | Score |
|---|---|
| Model alone (`model_only`) | 0/6 |
| With FAQ search (`with_search`) | 6/6 |

Reviewing `data/adapted.csv` after Adaptive Data ran showed that the generated `enhanced_completion` column dropped event-specific facts (replacing them with generic clarifying questions), while the original `question` and `answer` columns stayed intact. `pipeline.py` indexes `["question", "answer"]`, so retrieval stayed grounded on accurate event facts.

## Limits
Small FAQ and small keyword-based test set. Answers can be wrong; check the Unstop listing.

## Links
- Live app: https://campus-desk-rishwanth.streamlit.app/
- Demo video: https://drive.google.com/file/d/1gFtviPysC9ZIgJsrE8gLAg1_lZptLP-q/view?usp=sharing
