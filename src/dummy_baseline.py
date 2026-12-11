from sklearn.dummy import DummyClassifier


def run_dummy_baseline(
    X_train,
    y_train,
    X_test,
    y_test,
):
    """
    Evaluate a majority-class Dummy Classifier baseline.

    Parameters
    ----------
    X_train : pandas.DataFrame
        Training features.
    y_train : pandas.Series
        Training target labels.
    X_test : pandas.DataFrame
        Test features.
    y_test : pandas.Series
        Test target labels.

    Returns
    -------
    dict
        Training and test accuracy scores.
    """
    dummy = DummyClassifier(strategy="most_frequent")

    dummy.fit(X_train, y_train)

    train_accuracy = dummy.score(X_train, y_train)
    test_accuracy = dummy.score(X_test, y_test)

    return {
        "train_accuracy": train_accuracy,
        "test_accuracy": test_accuracy,
    }
