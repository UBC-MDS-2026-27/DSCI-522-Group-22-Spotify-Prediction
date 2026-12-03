"""Download the Spotify songs data set and save it as a CSV file.

The data set comes from the TidyTuesday project (2020-01-21). This script
downloads it from the given URL and writes it to the given path, creating the
folder if it doesn't exist.
"""

from pathlib import Path

import click
import requests


@click.command()
@click.option(
    "--url",
    type=str,
    required=True,
    help="URL of the raw Spotify songs CSV file to download.",
)
@click.option(
    "--write-to",
    type=click.Path(dir_okay=False, path_type=Path),
    required=True,
    help="Path to save the downloaded CSV file to (e.g. data/raw/spotify_songs.csv).",
)
def main(url, write_to):
    """Download the Spotify songs data set from URL and save it to WRITE_TO."""
    response = requests.get(url, timeout=60)
    response.raise_for_status()

    write_to.parent.mkdir(parents=True, exist_ok=True)
    write_to.write_bytes(response.content)

    click.echo(f"Saved {len(response.content):,} bytes to {write_to}")


if __name__ == "__main__":
    main()
