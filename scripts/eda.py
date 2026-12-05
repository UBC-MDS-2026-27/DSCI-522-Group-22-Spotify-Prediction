"""Generate exploratory tables and figures for the Spotify training data.

Summarizes the training dataset, playlist genre distribution, and
continuous audio features. Saves tables as CSV files and figures as PNG files.
"""

from pathlib import Path

import altair as alt
import click
import numpy as np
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
@click.option(
    "--figures-to",
    type=click.Path(file_okay=False, path_type=Path),
    required=True,
    help="Folder to save exploratory figures to (e.g. results/figures).",
)
def main(train_data, tables_to, figures_to):
    """Generate exploratory tables and figures from TRAIN_DATA."""
    train_df = pd.read_csv(train_data)

    tables_to.mkdir(parents=True, exist_ok=True)
    figures_to.mkdir(parents=True, exist_ok=True)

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


    # Figure 1
    genre_chart = (
        alt.Chart(genre_summary)
        .mark_bar()
        .encode(
            x=alt.X("Playlist genre:N", sort="-y", title="Playlist genre"),
            y=alt.Y("Number of songs:Q", title="Number of songs"),
            tooltip=["Playlist genre:N", "Number of songs:Q"]
        )
        .properties(
            width=600,
            height=350,
            title="Distribution of Playlist Genres"
        )
    )

    genre_chart.save(str(figures_to / "genre_distribution.png"))

    # Figure 2
    alt.data_transformers.disable_max_rows()

    energy_chart = (
        alt.Chart(train_df[[TARGET, "energy"]])
        .mark_boxplot()
        .encode(
            x=alt.X(
                "playlist_genre:N",
                title="Playlist genre",
                sort=genre_summary["Playlist genre"].tolist()
            ),
            y=alt.Y(
                "energy:Q",
                title="Energy (0–1)",
                scale=alt.Scale(domain=[0, 1])
            )
        )
        .properties(
            width=600,
            height=350,
            title="Energy Distribution by Playlist Genre"
        )
    )

    energy_chart.save(str(figures_to / "energy_by_genre.png"))

    # Figure 3
    plot_data = audio_data.copy()

    # Calculate distribution frequencies for each feature
    histogram_rows = []

    for feature in plot_data.columns:
        values = plot_data[feature].dropna()
        counts, edges = np.histogram(values, bins=25)

        for i in range(len(counts)):
            histogram_rows.append({
                "feature": feature,
                "bin_center": (edges[i] + edges[i + 1]) / 2,
                "count": counts[i]
            })

    histogram_df = pd.DataFrame(histogram_rows)

    # Create individual area plots with independent axes
    charts = []

    for feature in plot_data.columns:
        feature_hist = histogram_df[
            histogram_df["feature"] == feature
        ]

        chart = (
            alt.Chart(feature_hist)
            .mark_area(opacity=0.7)
            .encode(
                x=alt.X("bin_center:Q", title="Feature value"),
                y=alt.Y("count:Q", title="Number of songs")
            )
            .properties(
                width=250,
                height=130,
                title=feature
            )
        )

        charts.append(chart)

    # Arrange plots in 2 columns
    rows = [
        alt.hconcat(charts[i], charts[i + 1])
        for i in range(0, len(charts), 2)
    ]

    feature_chart = alt.vconcat(*rows)

    feature_chart.save(str(figures_to / "feature_distributions.png"))

if __name__ == "__main__":
    main()
