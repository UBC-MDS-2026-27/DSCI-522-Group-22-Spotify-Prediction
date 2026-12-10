import pandas as pd
import pytest

from src.clean_songs import clean_songs

KEEP = ["track_id", "playlist_genre", "energy"]
REQUIRED = ["playlist_genre", "energy"]


def test_keeps_first_occurrence_of_each_song():
    """A song on several playlists keeps only its first row."""
    data = pd.DataFrame(
        {
            "track_id": ["a", "b", "a"],
            "playlist_genre": ["pop", "rock", "rap"],
            "energy": [0.5, 0.7, 0.9],
        }
    )

    result = clean_songs(data, KEEP, "track_id", REQUIRED)

    assert result["track_id"].tolist() == ["a", "b"]
    assert result["playlist_genre"].tolist() == ["pop", "rock"]


def test_keeps_only_given_columns_and_drops_missing_values():
    """Extra columns are dropped, and so are rows missing a required value."""
    data = pd.DataFrame(
        {
            "playlist_name": ["x", "y", "z"],
            "energy": [0.5, None, 0.9],
            "playlist_genre": ["pop", "rock", "rap"],
            "track_id": ["a", "b", "c"],
        }
    )

    result = clean_songs(data, KEEP, "track_id", REQUIRED)

    expected = pd.DataFrame(
        {
            "track_id": ["a", "c"],
            "playlist_genre": ["pop", "rap"],
            "energy": [0.5, 0.9],
        }
    )
    pd.testing.assert_frame_equal(result, expected)


def test_empty_data_returns_empty_data_with_columns():
    """Empty input gives an empty result with the expected columns."""
    data = pd.DataFrame(columns=KEEP)

    result = clean_songs(data, KEEP, "track_id", REQUIRED)

    assert result.empty
    assert result.columns.tolist() == KEEP


def test_missing_column_raises_error():
    """A column that isn't in the data stops the function."""
    data = pd.DataFrame({"track_id": ["a"], "playlist_genre": ["pop"]})

    with pytest.raises(ValueError, match="missing from data: energy"):
        clean_songs(data, KEEP, "track_id", REQUIRED)


def test_non_dataframe_raises_error():
    """Input that isn't a DataFrame stops the function."""
    with pytest.raises(TypeError, match="must be a pandas DataFrame"):
        clean_songs([["a", "pop", 0.5]], KEEP, "track_id", REQUIRED)
