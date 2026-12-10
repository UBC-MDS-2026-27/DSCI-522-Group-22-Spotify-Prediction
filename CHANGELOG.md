# Changelog

## Fixes from earlier feedback (Milestone 4)

- **TA, Milestone 1:** The Code of Conduct did not include a separate section with clear examples of unacceptable behaviors.
  Added a dedicated "Unacceptable Behaviors" section with six specific examples, while preserving the original content and updating the section numbering. ([#109](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-22-Spotify-Prediction/issues/109))

- **Peer Reviewer 1 (waiwai9943): Reproducibility & Dependencies**
  The reviewer suggested explicitly listing the individual Python packages used in the analysis, even though the project is containerized.
  Added a table of all 13 direct Python dependencies and the pytest development dependency, including their versions and purposes. Clarified that the dependencies are locked in `uv.lock` and installed in the Docker environment. ([Peer review](https://github.com/UBC-MDS-2026-27/data-analysis-review-2026/issues/8), [#119](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-22-Spotify-Prediction/issues/119))
