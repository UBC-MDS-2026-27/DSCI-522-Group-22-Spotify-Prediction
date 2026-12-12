import pandas as pd
import pytest

# import feature_correlation() function from /src folder
import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.feature_correlation import feature_correlation

# Dummy data for testing feature_correlation() function
test_data_normal = pd.DataFrame(
        {
            "a": [1.0, 2.0, 3.0, 4.0],
            "b": [1.0, 2.0, 3.2, 4.2],
            "c": [4.0, 3.0, 2.0, 1.1],
            "d": [1.0, -1.0, 1.0, -1.0],
        }
    )
test_data_non_numeric = pd.DataFrame(
        {
            "a": ['str1', 'str2', 'str3', 'str4'],
            "b": [2.0, 4.0, 6.0, 8.0],
        }
    )
test_single_col_df = pd.DataFrame({"a": [1, 2, 3, 4]})
test_feature_list = ['a','b','c','d']
test_feature_set = set(test_feature_list)
test_feature_list_missing_cols = ['a','b','c','d','e']

# Normal cases 
## output dataframe based on `df` = test_data_normal and `feature_names` = test_feature_list is structured as expected
def test_output_dataframe_structured_as_expected():
    output = feature_correlation(test_data_normal, test_feature_list)
    assert list(output.columns) == ["feature_1", "feature_2", "abs_correlation"]
    assert set(zip(output["feature_1"], output["feature_2"])) == {
        ("a", "b"),
        ("a", "c"),
        ("a", "d"),
        ("b", "c"),
        ("b", "d"),
        ("c", "d"),
    }
    assert output["abs_correlation"].between(0, 1).all()

## calculated absolute pearson's correlation values are correct (for pos and neg correlations) across all test pairs
def test_calculates_correct_positive_and_negative_correlations():
    output = feature_correlation(test_data_normal, test_feature_list)
    assert output["abs_correlation"].tolist() == pytest.approx(
        [0.999, 0.999, 0.447, 0.999, 0.414, 0.438],
        abs=1e-3,
    )


# Edge case
## `df` and `feature_names` contain only one column - cannot make pairs between features, should return empty DataFrame
def test_feature_correlation_single_feature():
    result = feature_correlation(test_single_col_df, ["a"])
    assert result.empty

# Errors
## raises error if `df` is not a pandas DataFrame
def test_not_a_dataframe_raises_error():
    with pytest.raises(TypeError, match="df must be a pandas DataFrame"):
        feature_correlation([[1, 2], [3, 4]], test_feature_list)

## raises error if `feature_names` is not a list
def test_not_a_list_raises_error():
    with pytest.raises(TypeError, match="feature_names must be a list"):
        feature_correlation(test_data_normal, test_feature_set)     

## raises error if `feature_names` includes a column that is not in the DataFrame
def test_feat_list_missing_cols():
    with pytest.raises(ValueError, match="Columns not found in DataFrame"):
        feature_correlation(test_data_normal, test_feature_list_missing_cols)

## raises error if `feature_names` includes a column that is not numeric
def test_non_numeric_column_raises_error():
    with pytest.raises(TypeError, match="Columns must be numeric"):
        feature_correlation(test_data_non_numeric, ['a','b'])
