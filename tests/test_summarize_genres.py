import pandas as pd
import pytest

from src.summarize_genres import summarize_genres


def test_genre_counts():
    """Test genre counts and descending order."""
    data = pd.DataFrame(
        {"playlist_genre": ["rock", "pop", "pop", "rap", "rock", "pop"]}
    )

    result = summarize_genres(data, "playlist_genre")

    assert result["Playlist genre"].tolist() == ["pop", "rock", "rap"]
    assert result["Number of songs"].tolist() == [3, 2, 1]


def test_genre_percentages():
    """Test percentages rounded to one decimal place."""
    data = pd.DataFrame({"playlist_genre": ["pop", "pop", "rock"]})

    result = summarize_genres(data, "playlist_genre")

    assert result["Percentage (%)"].tolist() == [66.7, 33.3]


def test_single_genre():
    """Test a dataset containing only one genre."""
    data = pd.DataFrame({"playlist_genre": ["pop", "pop", "pop"]})

    result = summarize_genres(data, "playlist_genre")

    expected = pd.DataFrame(
        {
            "Playlist genre": ["pop"],
            "Number of songs": [3],
            "Percentage (%)": [100.0],
        }
    )

    pd.testing.assert_frame_equal(result, expected)


def test_missing_target_column():
    """Test a missing target column."""
    data = pd.DataFrame({"energy": [0.5, 0.8]})

    with pytest.raises(ValueError, match="target column"):
        summarize_genres(data, "playlist_genre")


def test_empty_dataset():
    """Test an empty dataset."""
    data = pd.DataFrame({"playlist_genre": []})

    with pytest.raises(ValueError, match="empty"):
        summarize_genres(data, "playlist_genre")


def test_missing_genre_values():
    """Test missing values in the target column."""
    data = pd.DataFrame({"playlist_genre": ["pop", None, "rock"]})

    with pytest.raises(ValueError, match="missing values"):
        summarize_genres(data, "playlist_genre")
