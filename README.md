# Churn Prediction 26/27

Kaggle class competition: predict churn for users of a music-streaming service from an
event log (2018-10-01 → 2018-11-20). Authors: David Cirnici, Kim Louis de Bagneux.

Project context and the findings that drive every decision are in [`CLAUDE.md`](CLAUDE.md);
the roadmap is in [`PLAN.md`](PLAN.md).

## Setup

```bash
# 1. clone
git clone git@github.com:cikfiddy1919/churn-prediction-26-27.git
cd churn-prediction-26-27

# 2. create the virtual environment (Python 3.13 was used; 3.11+ should work)
python3 -m venv .venv
source .venv/bin/activate

# 3. install dependencies
pip install -r requirements.txt

# 4. strip notebook outputs on commit — REQUIRED, once per clone
nbstripout --install --attributes .gitattributes
```

Step 4 matters: the filter lives in `.git/config`, which is **not** cloned. Skip it and
every notebook you commit carries ~800 KB of outputs, which makes diffs unreadable and
merge conflicts constant.

### Getting the data

The three files go in `data/raw/` (they are gitignored — 737 MB, never commit them):
`train.parquet`, `test.parquet`, `Example_submission.csv`.

Either download them by hand from the competition's **Data** tab and drop them in
`data/raw/`, or use the Kaggle CLI:

```bash
pip install kaggle          # then put your API token in ~/.kaggle/kaggle.json
kaggle competitions download -c <competition-slug> -p data/raw
unzip data/raw/*.zip -d data/raw && rm data/raw/*.zip
```

Replace `<competition-slug>` with the slug from the competition URL
(`kaggle.com/competitions/<slug>`). The competition is private, so you must have joined it.

### Running the EDA

```bash
jupyter lab notebooks/01_eda.ipynb
```

The first run builds the user-level aggregates into `data/interim/` (a few minutes);
later runs read them from there. Delete `data/interim/` to force a rebuild.
