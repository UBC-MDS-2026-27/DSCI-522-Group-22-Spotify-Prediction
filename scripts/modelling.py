"""Tune, fit, and evaluate a KNN classifier for Spotify playlist genre prediction.

Reads the processed training and test datasets, ranks audio features using
Mutual Information, compares feature subsets with cross-validation, tunes k,
and saves the final model and evaluation outputs.
"""

from pathlib import Path

import click
import joblib

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.feature_selection import mutual_info_classif
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from sklearn.dummy import DummyClassifier

TARGET = "playlist_genre"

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

DISCRETE_FEATURES = [
    True if feature in {"key", "mode"} else False for feature in FEATURES
]

FEATURE_SUBSET_ORDER = ["Top 3", "Top 5", "Top 8", "All 12"]


def save_cv_heatmap(results, output_path):
    """Save a heatmap of mean cross-validation accuracy."""
    heatmap_data = results.pivot(
        index="feature_subset",
        columns="k",
        values="mean_cv_accuracy",
    ).reindex(FEATURE_SUBSET_ORDER)

    fig, ax = plt.subplots(figsize=(20, 4))
    image = ax.imshow(heatmap_data, aspect="auto")

    ax.set_xticks(range(len(heatmap_data.columns)))
    ax.set_xticklabels(heatmap_data.columns)
    ax.set_yticks(range(len(heatmap_data.index)))
    ax.set_yticklabels(heatmap_data.index)
    ax.set_xlabel("Number of Neighbors (k)")
    ax.set_ylabel("Feature Subset")
    ax.set_title("KNN Cross-Validation Accuracy")

    for row_index in range(len(heatmap_data.index)):
        for column_index in range(len(heatmap_data.columns)):
            value = heatmap_data.iloc[row_index, column_index]
            ax.text(
                column_index,
                row_index,
                f"{value:.3f}",
                ha="center",
                va="center",
                fontsize=7,
            )

    fig.colorbar(image, ax=ax, label="Mean CV Accuracy")
    fig.tight_layout()
    fig.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(fig)


def run_cross_validation(
    X_train,
    y_train,
    feature_subsets,
    k_values,
    seed,
):
    """Evaluate feature subsets and k values using stratified 5-fold CV."""
    cv = StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=seed,
    )

    results = []

    for subset_name, subset_features in feature_subsets.items():
        for k in k_values:
            model = make_pipeline(
                StandardScaler(),
                KNeighborsClassifier(n_neighbors=k),
            )

            scores = cross_val_score(
                model,
                X_train[subset_features],
                y_train,
                cv=cv,
                scoring="accuracy",
                n_jobs=-1,
            )

            results.append(
                {
                    "feature_subset": subset_name,
                    "n_features": len(subset_features),
                    "k": k,
                    "mean_cv_accuracy": scores.mean(),
                    "std_cv_accuracy": scores.std(),
                }
            )

    return (
        pd.DataFrame(results)
        .sort_values(
            "mean_cv_accuracy",
            ascending=False,
        )
        .reset_index(drop=True)
    )

def run_dummy_baseline(
    X_train,
    y_train,
    X_test,
    y_test,
):
    """Evaluate a majority-class dummy classifier baseline."""
    dummy = DummyClassifier(strategy="most_frequent")

    dummy.fit(X_train, y_train)

    train_accuracy = dummy.score(X_train, y_train)
    test_accuracy = dummy.score(X_test, y_test)

    return {
        "train_accuracy": train_accuracy,
        "test_accuracy": test_accuracy,
    }

@click.command()
@click.option(
    "--train-input",
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
    required=True,
    help="Path to the processed training CSV file.",
)
@click.option(
    "--test-input",
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
    required=True,
    help="Path to the processed test CSV file.",
)
@click.option(
    "--output",
    type=click.Path(file_okay=False, path_type=Path),
    required=True,
    help="Root output folder for model results, figures, tables, and the fitted model.",
)
@click.option(
    "--seed",
    type=int,
    default=522,
    show_default=True,
    help="Random seed for the cross-validation folds.",
)
def main(train_input, test_input, output, seed):
    """Run feature selection, KNN tuning, final fitting, and test evaluation."""
    figures_dir = output / "figures"
    tables_dir = output / "tables"
    models_dir = output / "models"

    for directory in [figures_dir, tables_dir, models_dir]:
        directory.mkdir(parents=True, exist_ok=True)

    # Load the processed training and test datasets.
    train_df = pd.read_csv(train_input)
    test_df = pd.read_csv(test_input)

    required_columns = FEATURES + [TARGET]
    for dataset_name, dataset in [
        ("training", train_df),
        ("test", test_df),
    ]:
        missing_columns = sorted(set(required_columns) - set(dataset.columns))
        if missing_columns:
            raise click.ClickException(
                f"The {dataset_name} dataset is missing required columns: "
                f"{', '.join(missing_columns)}"
            )

    X_train = train_df[FEATURES]
    y_train = train_df[TARGET]
    X_test = test_df[FEATURES]
    y_test = test_df[TARGET]

    # Rank features using Mutual Information on training data only.
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)

    mi_scores = mutual_info_classif(
        X_train_scaled,
        y_train,
        discrete_features=DISCRETE_FEATURES,
        random_state=42,
    )

    feature_ranking = (
        pd.DataFrame(
            {
                "feature": FEATURES,
                "mi_score": mi_scores,
            }
        )
        .sort_values("mi_score", ascending=False)
        .reset_index(drop=True)
    )
    feature_ranking.to_csv(
        tables_dir / "feature_ranking.csv",
        index=False,
    )

    ranked_features = feature_ranking["feature"].tolist()
    feature_subsets = {
        "Top 3": ranked_features[:3],
        "Top 5": ranked_features[:5],
        "Top 8": ranked_features[:8],
        "All 12": ranked_features,
    }

    # Initial search across feature subsets and candidate k values.
    initial_results = run_cross_validation(
        X_train,
        y_train,
        feature_subsets,
        range(3, 201, 5),
        seed,
    )
    initial_results.to_csv(
        tables_dir / "cv_results.csv",
        index=False,
    )
    save_cv_heatmap(
        initial_results,
        figures_dir / "knn_cv_heatmap.png",
    )

    # Fine-tune k around the strongest region from the initial search.
    fine_results = run_cross_validation(
        X_train,
        y_train,
        feature_subsets,
        range(98, 108),
        seed,
    )
    fine_results.to_csv(
        tables_dir / "fine_cv_results.csv",
        index=False,
    )
    save_cv_heatmap(
        fine_results,
        figures_dir / "knn_fine_cv_heatmap.png",
    )

    dummy_results = run_dummy_baseline(
    X_train,
    y_train,
    X_test,
    y_test)

    dummy_test_accuracy = dummy_results["test_accuracy"]

    click.echo("\nDummy Classifier Baseline:")
    click.echo(f"Train Accuracy: {dummy_results['train_accuracy']:.4f}")
    click.echo(f"Test Accuracy: {dummy_test_accuracy:.4f}")

    # Fit the best configuration from the fine search on all training data.
    best_result = fine_results.iloc[0]
    best_subset_name = best_result["feature_subset"]
    final_features = feature_subsets[best_subset_name]
    final_k = int(best_result["k"])

    final_model = make_pipeline(
        StandardScaler(),
        KNeighborsClassifier(n_neighbors=final_k),
    )
    final_model.fit(X_train[final_features], y_train)

    # Evaluate once on the held-out test set.
    y_pred = final_model.predict(X_test[final_features])
    test_accuracy = accuracy_score(y_test, y_pred)

    # Compare dummy baseline and final KNN test accuracy.
    baseline_comparison = pd.DataFrame(
        [
            {
                "model": "Dummy Classifier",
                "test_accuracy": dummy_test_accuracy,
            },
            {
                "model": f"k-NN ({best_subset_name}, k={final_k})",
                "test_accuracy": test_accuracy,
            },
        ]
    )

    baseline_comparison.to_csv(
        tables_dir / "baseline_comparison.csv",
        index=False,
    )

    # Compare actual and predicted genre distributions.
    genres = sorted(set(y_test.unique()).union(set(y_pred)))

    distribution_df = pd.DataFrame(
        {
            "Actual": y_test.value_counts().reindex(genres, fill_value=0),
            "Predicted": pd.Series(y_pred).value_counts().reindex(genres, fill_value=0),
        }
    )

    distribution_df.to_csv(
        tables_dir / "genre_distribution.csv",
        index_label="playlist_genre",
    )

    ax = distribution_df.plot(
        kind="bar",
        figsize=(8, 4),
    )

    ax.set_xlabel("Playlist Genre")
    ax.set_ylabel("Number of Songs")
    ax.set_title("Actual vs. Predicted Genre Distribution")
    ax.tick_params(axis="x", rotation=45)
    ax.legend(title="Distribution")

    fig = ax.get_figure()
    fig.tight_layout()
    fig.savefig(
        figures_dir / "actual_vs_predicted_genre_distribution.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.close(fig)

    evaluation_results = pd.DataFrame(
        [
            {
                "feature_subset": best_subset_name,
                "features": ", ".join(final_features),
                "n_features": len(final_features),
                "k": final_k,
                "mean_cv_accuracy": best_result["mean_cv_accuracy"],
                "std_cv_accuracy": best_result["std_cv_accuracy"],
                "test_accuracy": test_accuracy,
                "seed": seed,
                "baseline_test_accuracy": dummy_results["test_accuracy"]
            }
        ]
    )
    evaluation_results.to_csv(
        tables_dir / "test_results.csv",
        index=False,
    )

    report = classification_report(
        y_test,
        y_pred,
        output_dict=True,
        zero_division=0,
    )
    pd.DataFrame(report).transpose().to_csv(
        tables_dir / "classification_report.csv",
        index=True,
    )

    # Save the fitted pipeline and the selected feature names.
    model_artifact = {
        "model": final_model,
        "features": final_features,
        "target": TARGET,
        "best_k": final_k,
        "feature_subset": best_subset_name,
        "seed": seed,
    }
    joblib.dump(model_artifact, models_dir / "final_knn_model.joblib")

    click.echo(f"Best feature subset: {best_subset_name}")
    click.echo(f"Selected k: {final_k}")
    click.echo(f"Mean CV accuracy: {best_result['mean_cv_accuracy']:.4f}")
    click.echo(f"Test accuracy: {test_accuracy:.4f}")
    click.echo(f"Saved outputs to: {output}")
    click.echo(f"Dummy baseline accuracy: {dummy_test_accuracy:.4f}")
    click.echo(f"Improvement over baseline: "f"{(test_accuracy - dummy_test_accuracy) * 100:.2f} percentage points")


if __name__ == "__main__":
    main()
