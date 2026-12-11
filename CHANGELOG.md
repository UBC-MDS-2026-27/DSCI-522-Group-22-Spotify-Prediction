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
