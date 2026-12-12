import pandas as pd
import pytest

from src.dummy_baseline import run_dummy_baseline


# Normal Case
def test_dummy_baseline_normal_case():
    """Test baseline accuracy with an imbalanced training dataset."""
    X_train = pd.DataFrame({"feature": [1, 2, 3, 4, 5, 6]})
    y_train = pd.Series(["rock", "rock", "rock", "rock", "pop", "pop"])

    X_test = pd.DataFrame({"feature": [7, 8, 9]})
    y_test = pd.Series(["rock", "pop", "rock"])

    result = run_dummy_baseline(X_train, y_train, X_test, y_test)

    assert result["train_accuracy"] == pytest.approx(4 / 6)
    assert result["test_accuracy"] == pytest.approx(2 / 3)


# Normal Case
def test_dummy_baseline_returns_accuracy_dictionary():
    """Test that the function returns both accuracy metrics."""
    X_train = pd.DataFrame({"feature": [1, 2, 3, 4]})
    y_train = pd.Series(["pop", "pop", "rock", "rock"])

    X_test = pd.DataFrame({"feature": [5, 6]})
    y_test = pd.Series(["pop", "rock"])

    result = run_dummy_baseline(X_train, y_train, X_test, y_test)

    assert isinstance(result, dict)
    assert set(result.keys()) == {"train_accuracy", "test_accuracy"}


# Edge Case
def test_dummy_baseline_single_class():
    """Test baseline behavior when training data contains one class."""
    X_train = pd.DataFrame({"feature": [1, 2, 3]})
    y_train = pd.Series(["rock", "rock", "rock"])

    X_test = pd.DataFrame({"feature": [4, 5]})
    y_test = pd.Series(["rock", "pop"])

    result = run_dummy_baseline(X_train, y_train, X_test, y_test)

    assert result["train_accuracy"] == 1.0
    assert result["test_accuracy"] == 0.5


# Error Case
def test_dummy_baseline_mismatched_training_lengths():
    """Test that mismatched training data lengths raise a ValueError."""
    X_train = pd.DataFrame({"feature": [1, 2, 3, 4]})
    y_train = pd.Series(["rock", "pop"])

    X_test = pd.DataFrame({"feature": [5, 6]})
    y_test = pd.Series(["rock", "pop"])

    with pytest.raises(ValueError):
        run_dummy_baseline(X_train, y_train, X_test, y_test)
