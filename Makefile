# Runs the whole analysis, from downloading the data to publishing the report.
#
# Run it in the container from the root of the repository:
#   docker compose run --rm analysis-env make all     # run everything
#   docker compose run --rm analysis-env make clean   # delete everything it made
#
# Make only reruns a step when its script or input files have changed.

.PHONY: all publish clean

DATA_URL = https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2020/2020-01-21/spotify_songs.csv

RAW = data/raw/spotify_songs.csv
CLEAN = data/processed/spotify_songs_clean.csv
TRAIN = data/processed/spotify_train.csv
TEST = data/processed/spotify_test.csv

# The validation script doesn't write any files, so this empty file marks that
# the data passed validation. Later steps depend on it, so they only run on
# validated data.
VALIDATED = results/validation_passed.txt

EDA_OUTPUTS = \
	results/tables/training_summary.csv \
	results/tables/genre_summary.csv \
	results/tables/feature_summary.csv \
	results/figures/genre_distribution.png \
	results/figures/energy_by_genre.png \
	results/figures/feature_distributions.png

MODEL_OUTPUTS = \
	results/tables/feature_ranking.csv \
	results/tables/cv_results.csv \
	results/tables/fine_cv_results.csv \
	results/tables/test_results.csv \
	results/tables/classification_report.csv \
	results/tables/genre_distribution.csv \
	results/figures/knn_cv_heatmap.png \
	results/figures/knn_fine_cv_heatmap.png \
	results/figures/actual_vs_predicted_genre_distribution.png \
	results/models/final_knn_model.joblib \
	results/tables/baseline_comparison.csv

REPORT_QMD = analysis/spotify-genre-prediction.qmd
REPORT_HTML = analysis/spotify-genre-prediction.html

# Run the whole analysis and publish the report.
all: publish

# Download the raw data.
$(RAW): scripts/download_data.py
	uv run python scripts/download_data.py \
		--url $(DATA_URL) \
		--write-to $(RAW)

# Clean the raw data, split it into training and test sets, and save the
# number of songs at each step and genre label conflicts.
# One run of the script writes all five files.
$(CLEAN) $(TRAIN) $(TEST) results/tables/song_counts.csv results/tables/genre_conflict_summary.csv &: scripts/clean_and_split_data.py src/clean_songs.py $(RAW)
	uv run python scripts/clean_and_split_data.py \
		--raw-data $(RAW) \
		--data-to data/processed \
		--tables-to results/tables \
		--seed 522

# Check the cleaned and training data. If a check fails, the script stops with
# an error and Make stops before the marker file is created.
$(VALIDATED): scripts/validate_data.py $(CLEAN) $(TRAIN)
	uv run python scripts/validate_data.py \
		--clean-data-path $(CLEAN) \
		--train-data-path $(TRAIN)
	mkdir -p results
	touch $(VALIDATED)

# Create the exploratory tables and figures from the training data.
$(EDA_OUTPUTS) &: scripts/eda.py src/summarize_genres.py $(TRAIN) $(VALIDATED)
	uv run python scripts/eda.py \
		--train-data $(TRAIN) \
		--tables-to results/tables \
		--figures-to results/figures

# Tune, fit and evaluate the k-NN model, and save its tables, figures and the
# fitted model.
$(MODEL_OUTPUTS) &: scripts/modelling.py src/dummy_baseline.py $(TRAIN) $(TEST) $(VALIDATED)
	uv run python scripts/modelling.py \
		--train-input $(TRAIN) \
		--test-input $(TEST) \
		--output results \
		--seed 522

# Render the report. It depends on every table and figure it shows, so it is
# rendered again whenever any of them change.
$(REPORT_HTML): $(REPORT_QMD) analysis/references.bib results/tables/song_counts.csv results/tables/genre_conflict_summary.csv $(EDA_OUTPUTS) $(MODEL_OUTPUTS)
	uv run quarto render $(REPORT_QMD)

# Copy the rendered report to docs/, where GitHub Pages serves it from.
publish: docs/index.html

docs/index.html: $(REPORT_HTML)
	mkdir -p docs
	cp $(REPORT_HTML) docs/index.html
	touch docs/.nojekyll

# Delete everything the pipeline made, so `make all` starts from scratch.
# docs/ is kept because GitHub Pages serves the report from it, and the next
# `make all` replaces it.
clean:
	rm -f data/raw/*.csv data/processed/*.csv
	rm -rf results
	rm -f $(REPORT_HTML)
