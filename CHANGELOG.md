# Changelog

## Fixes from earlier feedback (Milestone 4)

- **TA, Milestone 1:** The Code of Conduct did not include a separate section with clear examples of unacceptable behaviors.
  Added a dedicated "Unacceptable Behaviors" section with six specific examples, while preserving the original content and updating the section numbering. ([#109](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-22-Spotify-Prediction/issues/109))

- **TA, Milestone 1:** The Work Distribution section was expanded to provide clearer guidelines on how tasks are assigned and how workload imbalances are addressed. The revision also clarifies how responsibilities can be adjusted based on each week's tasks, availability, and progress. ([#103](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-22-Spotify-Prediction/issues/103))

  **Initial version:**
  > At each weekly meeting, we will split the milestone into small tasks, open a GitHub issue for each one, and assign it to a team member. Over the course, everyone should do a similar amount of coding, writing, and reviewing.

  **Revised version:**
  > During each weekly meeting, the team will review the upcoming milestone requirements and break the work into manageable tasks. For each task, the team will agree on its scope, expected effort, dependencies, and deliverable before creating a GitHub issue and assigning an owner.
  >
  > The team will aim for a fair and reasonably balanced contribution across coding, analysis, writing, testing, and reviewing. If one member takes on substantially more work in a given week because of task complexity, an unexpected issue, or a teammate’s limited availability, the team will acknowledge the difference and agree on a way to rebalance the workload. This may include redistributing remaining tasks, having another member assist with the work, or assigning the member with the lighter workload additional responsibilities in the following week. Workload adjustments will be discussed and recorded in the relevant GitHub issues so that expectations are clear.
  >
  > Members should provide progress updates and raise difficulties or blockers as early as possible. Task assignments can be revisited during the week if the original estimates prove inaccurate or circumstances change.

- **TA, Milestone 1:** The Deadlines section was expanded to provide clearer guidelines for setting internal deadlines, managing task completion, and ensuring timely milestone submissions. ([#103](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-22-Spotify-Prediction/issues/103))

  **Initial version:**
  > Deadlines for individual items will be assigned during meetings. The proof-reader will review the work and ensure that the final version is ready for submission, and will create the required GitHub release.

  **Revised version:**
  > Deadlines for individual tasks will be agreed upon and assigned during weekly meetings. Each member is responsible for completing their assigned tasks by the agreed deadlines and communicating any anticipated delays as early as possible.
  >
  > At the beginning of each milestone, the team will work backwards from the official submission deadline to set internal deadlines for completing individual tasks, opening pull requests, reviewing and merging contributions, and preparing the final submission. Internal deadlines should leave sufficient time for integration, resolving merge conflicts or technical issues, incorporating review feedback, and completing a final quality check. These dates and the person responsible for each deliverable will be recorded in the relevant GitHub issues.
  >
  > The team will aim to complete implementation and open pull requests ahead of the final internal review period, rather than waiting until the official submission deadline. Reviewers should have time to provide feedback, and authors should have time to address requested changes before the work is merged.
  > 
  > The proofreader will also create the required GitHub release for the milestone. The team will confirm that the final submission and release are complete before the official deadline.

**TA, Milestone 1:** Proper, formal citation with individual "reference" tab is needed to formally cite references regardless of data source in the README
  Added the reference tab to README. ([#123](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-22-Spotify-Prediction/pull/123))

**TA, Milestone 1:** Add short explanation about dataset (name, how they collected, how many samples are included, etc.). Even for summary, this should be introduced.
  Updated report summary to include dataset details including name, reference, how data was collected (with spotifyr package, with reference) and number of unique examples (songs) in the cleaned dataset. ([#123](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-22-Spotify-Prediction/pull/123))

**TA, Milestone 1:** More details on the parts of the project where AI was used should be added to the AI use statement.
  Added the tools we used and examples of what we used them for to the "Use of generative AI" section of the README. ([#115](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-22-Spotify-Prediction/pull/115))

**Peer review (reviewer: @berrypop-web):** Comment: Report presentation: code is visible and numbers are typed by hand.
  **Updated Version**: Updated and polished report to hide all in-line code chunks and write result values in line as code to keep them live in `analysis/spotify-genre-prediction.qmd`. ([#107](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-22-Spotify-Prediction/pull/107))

**Peer review (reviewer: @tnymayaro):** A few consistency fixes:
- Comment:The model's name switches between k-NN and KNN as well as between "neighbours" and "neighbors". Pick one of each.
  **Revised Version**: Updated report to consistently refer to 'k-NN' (replacing all use of 'KNN') in `analysis/spotify-genre-prediction.qmd`. ([#107](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-22-Spotify-Prediction/pull/107))
- Comment: "latin" is lowercase in the Summary and Introduction but capitalized everywhere else.
  **Revised Version**: Updated report to consistently capitalize Latin in `analysis/spotify-genre-prediction.qmd`. ([#128](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-22-Spotify-Prediction/pull/128))
- Comment: The Introduction says streaming platforms hold "tens of millions" of songs, but the Apple source you cite is titled "Celebrating 100 million songs".
  Response: We chose to keep this as "tens of millions" to keep general as this line is a general comment on all streaming platforms.

**Peer review (reviewer: @tnymayaro):** Comment: The Discussion says the data was collected in 2020–2021, but the dataset was published through TidyTuesday in January 2020, so it must have been collected before then.
  **Revised Version**: Updated the Discussion in `analysis/spotify-genre-prediction.qmd` to say the data was collected at a single point in time and published through TidyTuesday in January 2020. ([#129](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-22-Spotify-Prediction/issues/129))
 
- **Peer Reviewer (berrypop-web): Model Evaluation – Baseline Comparison**  
  The reviewer noted that the reported 50.56% test accuracy lacked a baseline for comparison, making it difficult to assess the model's performance. They suggested adding a `DummyClassifier(strategy="most_frequent")` to provide a reference point.  
  Added a Dummy Classifier baseline, achieving 19.04% test accuracy, and generated a comparison table against the final k-NN model. Updated the Methods section to explain the baseline and highlight the 31.52 percentage-point improvement, providing clearer context for interpreting model performance. ([Peer Review](https://github.com/UBC-MDS-2026-27/data-analysis-review-2026/issues/8#issuecomment-7544489024), [#124](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-22-Spotify-Prediction/issues/124))

  **Initial version:**
  > No baseline model was included. The Methods section reported the k-NN test accuracy (50.56%) without a reference model for comparison.

  **Revised version:**
  > - Added a Dummy Classifier using the most_frequent strategy as a baseline model.
  > 
  > - Added a comparison table showing the test accuracy of the Dummy Classifier (19.04%) and final k-NN model (50.56%).
  > 
  > - Updated the Methods section to explain the baseline, report the 31.52 percentage-point improvement, and provide context for evaluating model performance.

- **Peer Reviewer 1 (waiwai9943): Reproducibility & Dependencies**
  The reviewer suggested explicitly listing the individual Python packages used in the analysis, even though the project is containerized.
  Added a table of all 13 direct Python dependencies and the pytest development dependency, including their versions and purposes. Clarified that the dependencies are locked in `uv.lock` and installed in the Docker environment. ([Peer review](https://github.com/UBC-MDS-2026-27/data-analysis-review-2026/issues/8), [#119](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-22-Spotify-Prediction/issues/119), [PR #122](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-22-Spotify-Prediction/pull/122))

  **Initial version:**
  > ## Dependencies
  >
  > The project environment is managed through Docker to ensure reproducibility across different operating systems. The following tools and versions are used within the project environment:
  >
  > - [uv](https://docs.astral.sh/uv/) 0.13.7
  >
  > - [Quarto](https://quarto.org/) 1.11.9
  >
  > - Python 3.13
  >
  > Users do not need to install these dependencies individually on their local machines to run the analysis. Docker will provide the required environment.

  **Revised version:**
  > ## Dependencies
  >
  > The project environment is managed through Docker to ensure reproducibility across different operating systems. The following tools and versions are used within the project environment:
  >
  > - [uv](https://docs.astral.sh/uv/) 0.13.7
  >
  > - [Quarto](https://quarto.org/) 1.11.9
  >
  > - Python 3.13
  >
  > ### Python packages
  >
  > The following Python packages are specified in [`pyproject.toml`](pyproject.toml):
  >
  > | Package | Version | Purpose |
  > |---|---|---|
  > | altair | 6.3.0 | Data visualization |
  > | click | 8.5.1 | Command-line interfaces |
  > | ipykernel | 7.4.0 | Python kernel |
  > | jupyter | 1.1.1 | Notebook execution |
  > | matplotlib | 3.11.2 | Data visualization |
  > | nbclient | 0.11.0 | Notebook execution |
  > | numpy | 2.5.5 | Numerical computation |
  > | pandas | 3.1.1 | Data manipulation |
  > | pandera | 0.36.0 | Data validation |
  > | pyyaml | 6.0.3 | YAML processing |
  > | requests | 2.34.2 | Data downloading |
  > | scikit-learn | 1.9.1 | Machine learning |
  > | vl-convert-python | 1.9.0.post1 | Chart export |
  > | pytest | 9.2.0 | Unit testing (development dependency) |
  >
  > Python dependencies are locked in [`uv.lock`](uv.lock) and installed in the Docker environment using `uv sync --locked`.
  >
  > Users do not need to install these dependencies individually on their local machines to run the analysis. Docker will provide the required environment.

- **Peer Reviewer 1: Deduplication Strategy & Potential Label Noise**
  The reviewer noted that retaining only the first occurrence of each track may assign genre labels arbitrarily when a song appears in playlists of different genres.
  Added reproducible statistics before deduplication and expanded the Methods and Discussion sections to explain potential label noise. Among 3,166 repeated tracks, 1,687 (53.28%) had multiple playlist genres, representing 5.95% of all unique tracks. The original deduplication strategy and modelling workflow were preserved. ([Peer review](https://github.com/UBC-MDS-2026-27/data-analysis-review-2026/issues/8), [#120](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-22-Spotify-Prediction/issues/120), [PR #127](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-22-Spotify-Prediction/pull/127))

  **Data download and cleaning — Initial version:**
  > To prepare and clean the dataset, we kept only the columns needed for modelling: each song’s ID, title, artist, playlist genre (our target), and Spotify’s twelve numeric audio features (such as energy and tempo). Duplicate entries could put the same song in both the training and test sets and make a test score look better than it is. To prevent data leakage of this sort, we retain only the first occurrence of each song.

  **Data download and cleaning — Revised version:**
  > To prepare and clean the dataset, we kept only the columns needed for modelling: each song’s ID, title, artist, playlist genre (our target), and Spotify’s twelve numeric audio features (such as energy and tempo). Duplicate entries could put the same song in both the training and test sets and make a test score look better than it is. To prevent data leakage of this sort, we retain only the first occurrence of each song.
  >
  > Of the 28,356 unique tracks in the raw dataset, 3,166 appeared more than once. Among these repeated tracks, 1,687 (53.28%) were associated with more than one playlist genre, representing 5.95% of all unique tracks. For these songs, retaining only the first occurrence means that the retained genre label depends on the original row order. Although this strategy prevents data leakage from duplicate songs, it may introduce ambiguity into the target labels.

  **Discussion — Initial version:**
  > A key assumption of this analysis is that the provided target genres are an accurate representation of the true genre of the songs used in both training and testing. However, this was ultimately influenced by our initial decision to keep only the first occurrence of songs that were classified to multiple different genres, which itself illustrates the difficulty of defining one specific genre for any given song. Music genres are inherently subjective labels that can be vary across listeners and over time. Because all our data came from a single streaming service (Spotify) and was collected in one specific time range (2020-2021), this model may not generalize well to music genre classification from other time ranges or streaming platforms.

  **Discussion — Revised version:**
  > A key assumption of this analysis is that the provided target genres are an accurate representation of the true genre of the songs used in both training and testing. However, 5.95% of unique tracks in the raw dataset appeared under multiple playlist genres. Retaining only the first occurrence assigns a single genre based on the original row order, which may introduce potential label noise and contribute to overlapping genre boundaries. This percentage should not be interpreted as a mislabeling rate, since a song may legitimately belong to multiple genres. Music genres are inherently subjective labels that can vary across listeners and over time. Because all our data came from a single streaming service (Spotify) and was collected in one specific time range (2020-2021), this model may not generalize well to music genre classification from other time ranges or streaming platforms.
