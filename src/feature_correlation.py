""" Calculate correlation between all feature pairs 

Function takes a dataframe and a list of the names of all the features being used and 
calculates the absolute value of the Pearson correlation between all possible feature pairs.

*Attribution: This function was adapted from https://github.com/UBC-MDS/DSCI_522_project-template-breast-cancer-predictor/blob/3.0.0/scripts/validate_split_data.py
and from code in the DSCI 522 Textbook (https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pandera.html#no-anomalous-correlations), 
with edits debugged with helped from Claude (Sonnet 5.5)
    

Parameters
__________
df : pandas.DataFrame
    The dataframe 
feature_names : list of numeric columns/features to be examined
    Calculate the absolute Pearson's correlation between all pairs of features in the list

Returns 
_______
pandas.DataFrame
    One row per feature pair, with the columns "feature_1", "feature_2" 
    (the names of each feature in the pair), and "abs_correlation" (the calculated absolute 
    Pearson's correlation value for that pair).

Raises 
______
TypeError 
    If `df` is not a pandas DataFrame, `feature_names` is not a list, or the columns listed in `feature_names` are not numeric.
ValueError 
    If columns in `feature_names` are not within the pandas DataFrame.

Examples
________
>>> data = pd.DataFrame(
        {
            "a": [1.0, 2.0, 3.0, 4.0],
            "b": [1.0, 2.0, 3.2, 4.2],
            "c": [4.0, 3.0, 2.0, 1.1],
            "d": [1.0, -1.0, 1.0, -1.0],
        }
    )
>>> feature_correlation(data, ['a','b','c','d'])
      feature1 feature2 abs_correlation
    0     a      b     0.999315
    1     a      c     0.999681
    2     a      d     0.447214
    3     b      c     0.999378
    4     b      d     0.413803
    5     c      d     0.437854
"""
import pandas as pd

def feature_correlation(df, feature_names):
    # data checks/raise errors where fails
    if not isinstance(df, pd.DataFrame):
        raise TypeError("df must be a pandas DataFrame.")

    if not isinstance(feature_names, list):
        raise TypeError("feature_names must be a list.")

    missing = [name for name in feature_names if name not in df.columns]
    if missing:
        raise ValueError(f"Columns not found in DataFrame: {missing}")

    non_numeric = [
        name for name in feature_names
        if not pd.api.types.is_numeric_dtype(df[name])
    ]
    if non_numeric:
        raise TypeError(f"Columns must be numeric: {non_numeric}")

    # correlation calculations
    corr = df[feature_names].select_dtypes("number").corr().abs()
    cols = corr.columns

    # build return dataframe containing feature pairs and abs correlation calculated
    pairs_corr = pd.DataFrame(
        [
            (a, b, corr.loc[a, b])
            for i, a in enumerate(cols)
            for b in cols[i + 1:]
        ],
        columns=["feature_1", "feature_2", "abs_correlation"],
    )

    return pairs_corr