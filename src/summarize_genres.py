import pandas as pd


def summarize_genres(data: pd.DataFrame, target: str) -> pd.DataFrame:
    """Summarize the distribution of playlist genres.

    Parameters
    ----------
    data : pandas.DataFrame
        Dataset containing playlist genre information.
    target : str
        Name of the column containing playlist genres.

    Returns
    -------
    pandas.DataFrame
        Genre counts and percentages, sorted by count in
        descending order, with percentages rounded to one
        decimal place.

    Raises
    ------
    ValueError
        If the target column is missing, the dataset is
        empty, or the target column contains missing values.
    """
    if target not in data.columns:
        raise ValueError(f"The target column '{target}' is missing.")

    if data.empty:
        raise ValueError("The dataset is empty.")

    if data[target].isna().any():
        raise ValueError("The target column contains missing values.")

    genre_summary = (
        data[target]
        .value_counts()
        .rename_axis("Playlist genre")
        .reset_index(name="Number of songs")
    )

    genre_summary["Percentage (%)"] = (
        genre_summary["Number of songs"] / len(data) * 100
    ).round(1)

    return genre_summary
