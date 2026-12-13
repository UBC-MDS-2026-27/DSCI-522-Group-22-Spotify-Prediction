"""
Validation checks on the raw, cleaned and split Spotify songs data set.

Reads the raw data and the cleaned and split datasets and runs the 11 data
validation checks. Every failed check on the clean data set stops the script
with an error to prompt a person to look at it before allowing the data to
proceed to EDA and analysis. Anamolous correlations detected on the training
data set raise a warning for to flag further investigation.

The numbered checks are detailed in the data validation checklist:
https://ubc-mds.github.io/DSCI_522_dsci-workflows_students/assignments/milestone3.html#add-data-validation-checks

Attribution: This script is adapted from Timbers et al. Breast Cancer Predictor
(https://github.com/UBC-MDS/DSCI_522_project-template-breast-cancer-predictor/blob/2.0.0/scripts/validate_split_data.py)
and DSCI 522 Textbook on pandera package (https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pandera.html)
"""

import os
import sys

import click
import pandas as pd
import pandera.pandas as pa

# import feature_correlation() function from /src folder
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.feature_correlation import feature_correlation

# define expected columns
FEATURES = [
    "danceability",
    "energy",
    "key",
    "loudness",
    "mode",
    "speechiness",
    "acousticness",
    "instrumentalness",
    "liveness",
    "valence",
    "tempo",
    "duration_ms",
]
TARGET = "playlist_genre"
ID_COLUMNS = ["track_id", "track_name", "track_artist"]
COLUMN_NAMES = ID_COLUMNS + [TARGET] + FEATURES


@click.command()
@click.option(
    "--clean-data-path",
    type=click.Path(exists=True, dir_okay=False),
    required=True,
    help="Path to the clean data file (spotify_songs_clean.csv).",
)
@click.option(
    "--train-data-path",
    type=click.Path(exists=True, dir_okay=False),
    required=True,
    help="Path to the train data set (spotify_train.csv).",
)
def main(clean_data_path, train_data_path):
    """Validate the cleaned dataset"""
    # check 1: correct data file format (.csv)
    if not clean_data_path.endswith(".csv"):
        raise click.ClickException(f"Expected a .csv file, but got {clean_data_path}.")
    try:
        clean_data = pd.read_csv(
            clean_data_path, skip_blank_lines=False, index_col=None
        )
        train_data = pd.read_csv(train_data_path, index_col=None)
    except (pd.errors.ParserError, pd.errors.EmptyDataError, UnicodeDecodeError) as e:
        raise click.ClickException(f"{clean_data} is not a comma-separated file: {e}")

    # check 2: correct column names
    clean_data_cols = clean_data.columns.tolist()
    if clean_data_cols != COLUMN_NAMES:
        raise click.ClickException("Column names do not match expected.")

    # check 3: no empty observations
    empty = clean_data.index[
        clean_data.drop(columns="track_id").isna().all(axis="columns")
    ]
    if not empty.empty:
        raise click.ClickException(
            "Empty rows found on these lines of file: "
            + ", ".join(str(i + 1) for i in empty)
        )

    # pandera schema
    # make sure all numeric columns are as float64 not int64 for pandera checks
    num_cols = clean_data.select_dtypes(include="number").columns
    clean_data[num_cols] = clean_data[num_cols].astype(float)
    schema = pa.DataFrameSchema(
        # check 5: correct data types in each column - specified datatypes expected for each feature
        # check 7: no outlier or anomalous values - defined expected ranges of each feature,
        # based on data dictionary for the Spotify TidyTuesday project (2020-01-21)
        {
            "track_id": pa.Column(str),
            "track_name": pa.Column(str, nullable=True),
            "track_artist": pa.Column(str, nullable=True),
            # check 8: correct category levels, i.e., consistent spelling of genre category levels
            "playlist_genre": pa.Column(
                str, pa.Check.isin(["edm", "latin", "pop", "r&b", "rap", "rock"])
            ),
            "danceability": pa.Column(float, pa.Check.between(0, 1)),
            "energy": pa.Column(float, pa.Check.between(0, 1)),
            "key": pa.Column(float, pa.Check.between(-1, 12)),
            "loudness": pa.Column(float, pa.Check.between(-70, 3)),
            "mode": pa.Column(float, pa.Check.between(0, 1)),
            "speechiness": pa.Column(float, pa.Check.between(0, 1)),
            "acousticness": pa.Column(float, pa.Check.between(0, 1)),
            "instrumentalness": pa.Column(float, pa.Check.between(0, 1)),
            "liveness": pa.Column(float, pa.Check.between(0, 1)),
            "valence": pa.Column(float, pa.Check.between(0, 1)),
            "tempo": pa.Column(float, pa.Check.between(0, 300)),
            "duration_ms": pa.Column(float, pa.Check.between(2000, 520000)),
        },
        # check 6: no duplicates across entire dataset
        unique=COLUMN_NAMES,
        report_duplicates="exclude_first",
        checks=[
            # check 4: missingness not beyond expected threshold (here, no missing values expected)
            pa.Check(
                lambda df: ~df.isna().all(axis="columns"),
                ignore_na=False,
                error="Empty rows found",
            )
        ],
    )
    # lazy=True: run all the checks and report every failure, not only the first
    try:
        schema.validate(clean_data, lazy=True)
    except pa.errors.SchemaErrors as e:
        failures = e.failure_cases[["column", "check", "failure_case", "index"]]
        raise click.ClickException(
            f"The clean data failed validation:\n{failures.to_string(index=False)}"
        )

    # check 9: target variable (playlist_genre) follows expected distribution and does not violate minimum class share
    target_schema = pa.DataFrameSchema(
        {
            "playlist_genre": pa.Column(
                str,
                pa.Check(
                    lambda playlist_genre: playlist_genre.value_counts(
                        normalize=True
                    ).min()
                    >= 0.1,
                    error="A class of the target is less than 10% of the rows.",
                ),
                nullable=True,
            )
        }
    )

    try:
        target_schema.validate(clean_data)
    except pa.errors.SchemaErrors as e:
        raise click.ClickException(
            "The target (playlist_genre) does not follow expected distribution and violates the minimum class share threshold."
        )

    """Check target distribution and correlations in the training dataset"""

    # Attribution: the following function and schema was adapted from the code in DSCI 522 Textbook, with edits debugged with helped from Claude (Sonnet 5.5)
    # Function for checking correlation between all features and multiclass target by converting to target to 6 dummy variables
    def max_feature_target_corr(df, target="playlist_genre"):
        num_cols = df.select_dtypes("number").columns.drop(target, errors="ignore")
        dummies = pd.get_dummies(df[target]).astype(float)
        ovr = pd.DataFrame(
            {cls: df[num_cols].corrwith(dummies[cls]) for cls in dummies}
        )
        return ovr.abs().max().max()

    correlation_schema = pa.DataFrameSchema(
        checks=[
            # check 10: no anomalous correlations between target variable classes and features -  a feature that
            # almost gives away a single genre may suggest a data leak/need for investigation
            pa.Check(
                lambda df: max_feature_target_corr(df) < 0.99,
                error="A feature's correlation with a single target genre is 0.99 or more.",
                raise_warning=True,
            ),
            # check 11: no anomalous correlations between feature variables
            pa.Check(
                lambda df: not (
                    feature_correlation(df, FEATURES)["abs_correlation"] >= 0.95
                ).any(),
                error="Two features have a correlation of 0.95 or more.",
                raise_warning=True,
            ),
        ]
    )

    try:
        correlation_schema.validate(train_data)
    except pa.errors.SchemaErrors as e:
        raise click.ClickException(
            f"The training data was flagged for anomalous correlations: {e}"
        )

    print("Data successfully passed all validation checks.")


if __name__ == "__main__":
    main()
