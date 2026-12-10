import pandas as pd


def clean_songs(
    data: pd.DataFrame,
    keep_columns: list[str],
    id_column: str,
    required_columns: list[str],
) -> pd.DataFrame:
    """Clean the Spotify songs data so there is one complete row per song.

    Keeps only the given columns, keeps the first occurrence of each song
    (songs appear once for every playlist they are on), and drops rows with
    missing values in any of the required columns.

    Parameters
    ----------
    data : pandas.DataFrame
        Raw songs data, with one row per playlist entry.
    keep_columns : list of str
        Columns to keep, in the order they should appear in the output.
    id_column : str
        Column that identifies a song, used to find duplicates.
    required_columns : list of str
        Columns that must not be missing. Rows with a missing value in any
        of these columns are dropped.

    Returns
    -------
    pandas.DataFrame
        The cleaned data, with only `keep_columns`, one row per song and a
        fresh index starting at 0.

    Raises
    ------
    TypeError
        If `data` is not a pandas DataFrame.
    ValueError
        If `id_column` or `required_columns` aren't in `keep_columns`, or if
        any of the columns are missing from `data`.
    """
    if not isinstance(data, pd.DataFrame):
        raise TypeError("data must be a pandas DataFrame.")

    not_kept = [
        column
        for column in [id_column] + list(required_columns)
        if column not in keep_columns
    ]
    if not_kept:
        raise ValueError(
            f"These columns must also be in keep_columns: {', '.join(not_kept)}"
        )

    missing = [column for column in keep_columns if column not in data.columns]
    if missing:
        raise ValueError(f"These columns are missing from data: {', '.join(missing)}")

    return (
        data[keep_columns]
        .drop_duplicates(subset=id_column, keep="first")
        .dropna(subset=required_columns)
        .reset_index(drop=True)
    )
