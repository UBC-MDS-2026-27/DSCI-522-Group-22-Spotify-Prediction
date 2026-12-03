"""Clean the raw Spotify songs data and split it into training and test sets.

Keeps the song identifiers, the target (playlist genre) and the twelve audio
features, keeps only the first occurrence of each song (songs appear once per
playlist they are on), and drops rows with missing values in the target or
features. The cleaned data is then split into stratified training and test
sets. Also saves a table with the number of songs at each step.
"""

from pathlib import Path

import click
import pandas as pd
from sklearn.model_selection import train_test_split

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


@click.command()
@click.option(
    "--raw-data",
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
    required=True,
    help="Path to the raw Spotify songs CSV file (e.g. data/raw/spotify_songs.csv).",
)
@click.option(
    "--data-to",
    type=click.Path(file_okay=False, path_type=Path),
    required=True,
    help="Folder to save the cleaned, training and test CSV files to "
    "(e.g. data/processed).",
)
@click.option(
    "--tables-to",
    type=click.Path(file_okay=False, path_type=Path),
    required=True,
    help="Folder to save the table of song counts to (e.g. results/tables).",
)
@click.option(
    "--test-size",
    type=click.FloatRange(0, 1, min_open=True, max_open=True),
    default=0.2,
    show_default=True,
    help="Proportion of songs to put in the test set.",
)
@click.option(
    "--seed",
    type=int,
    default=522,
    show_default=True,
    help="Random seed for the train/test split.",
)
def main(raw_data, data_to, tables_to, test_size, seed):
    """Clean RAW_DATA, split it, and save the results to DATA_TO and TABLES_TO."""
    spotify_raw = pd.read_csv(raw_data)

    spotify_clean = (
        spotify_raw[ID_COLUMNS + [TARGET] + FEATURES]
        .drop_duplicates(subset="track_id", keep="first")
        .dropna(subset=[TARGET] + FEATURES)
        .reset_index(drop=True)
    )

    train_df, test_df = train_test_split(
        spotify_clean,
        test_size=test_size,
        stratify=spotify_clean[TARGET],
        random_state=seed,
    )

    data_to.mkdir(parents=True, exist_ok=True)
    spotify_clean.to_csv(data_to / "spotify_songs_clean.csv", index=False)
    train_df.to_csv(data_to / "spotify_train.csv", index=False)
    test_df.to_csv(data_to / "spotify_test.csv", index=False)

    song_counts = pd.DataFrame(
        {
            "Data set": [
                "Raw (one row per playlist entry)",
                "Cleaned (one row per song)",
                "Training set",
                "Test set",
            ],
            "Number of rows": [
                len(spotify_raw),
                len(spotify_clean),
                len(train_df),
                len(test_df),
            ],
        }
    )
    tables_to.mkdir(parents=True, exist_ok=True)
    song_counts.to_csv(tables_to / "song_counts.csv", index=False)

    click.echo(song_counts.to_string(index=False))


if __name__ == "__main__":
    main()
