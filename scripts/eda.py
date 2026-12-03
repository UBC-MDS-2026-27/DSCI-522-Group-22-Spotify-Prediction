"""Generate exploratory data analysis tables for the Spotify training data.

Summarizes the training dataset, playlist genre distribution, and
continuous audio features. Saves the results as CSV files.
"""

from pathlib import Path

import click
import pandas as pd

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


@click.command()
@click.option(
    "--train-data",
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
    required=True,
    help="Path to the processed training CSV file "
    "(e.g. data/processed/spotify_train.csv).",
)
@click.option(
    "--tables-to",
    type=click.Path(file_okay=False, path_type=Path),
    required=True,
    help="Folder to save exploratory tables to (e.g. results/tables).",
)
def main(train_data, tables_to):
    """Generate exploratory tables from TRAIN_DATA and save them to TABLES_TO."""
    train_df = pd.read_csv(train_data)

    tables_to.mkdir(parents=True, exist_ok=True)

    # Training data overview
    training_summary = pd.DataFrame(
        {
            "Metric": [
                "Training set",
                "Number of playlist genres",
                "Missing values",
            ],
            "Value": [
                train_df.shape[0],
                train_df[TARGET].nunique(),
                train_df[FEATURES + [TARGET]].isna().sum().sum(),
            ],
        }
    )

    training_summary.to_csv(tables_to / "training_summary.csv", index=False)

    # Table 1: Distribution of playlist genres
    genre_summary = (
        train_df[TARGET]
        .value_counts()
        .rename_axis("Playlist genre")
        .reset_index(name="Number of songs")
    )

    genre_summary["Percentage (%)"] = (
        genre_summary["Number of songs"] / len(train_df) * 100
    ).round(1)

    genre_summary.to_csv(tables_to / "genre_summary.csv", index=False)

    # Table 2: Descriptive statistics of continuous audio features
    continuous_features = [
        feature for feature in FEATURES if feature not in ["key", "mode"]
    ]

    audio_data = train_df[continuous_features].copy()
    audio_data["duration_ms"] = audio_data["duration_ms"] / 1000
    audio_data = audio_data.rename(columns={"duration_ms": "duration (seconds)"})

    feature_summary = (
        audio_data.agg(["mean", "std", "min", "max"])
        .T.rename(
            columns={
                "mean": "Mean",
                "std": "SD",
                "min": "Min",
                "max": "Max",
            }
        )
        .rename_axis("Audio feature")
        .reset_index()
        .round(3)
    )

    feature_summary.to_csv(tables_to / "feature_summary.csv", index=False)

    click.echo("Training data overview:")
    click.echo(training_summary.to_string(index=False))

    click.echo("\nTable 1: Distribution of playlist genres")
    click.echo(genre_summary.to_string(index=False))

    click.echo("\nTable 2: Descriptive statistics of continuous audio features")
    click.echo(feature_summary.to_string(index=False))


if __name__ == "__main__":
    main()
