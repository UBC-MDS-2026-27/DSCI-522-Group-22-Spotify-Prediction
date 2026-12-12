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
    Added the reference tab to README. ([#123](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-22-Spotify-Prediction/pull/123))

## Fixes from Peer review (Milestone 4)
**Peer review (reviewer: @berrypop-web):** Report presentation: code is visible and numbers are typed by hand.
    Updated and polished report to hide all in-line code chunks and write result values in line as code to keep them live in `analysis/spotify-genre-prediction.qmd`. ([#107](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-22-Spotify-Prediction/pull/107))

**Peer review (reviewer: @tnymayaro):** A few consistency fixes:
- The model's name switches between k-NN and KNN as well as between "neighbours" and "neighbors". Pick one of each.
  Updated report to consistently refer to 'k-NN' (replacing all use of 'KNN') in `analysis/spotify-genre-prediction.qmd`. ([#107](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-22-Spotify-Prediction/pull/107))
- "latin" is lowercase in the Summary and Introduction but capitalized everywhere else.
  Updated report to consistently capitalize Latin in `analysis/spotify-genre-prediction.qmd`. ([#128](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-22-Spotify-Prediction/pull/128))
- The Introduction says streaming platforms hold "tens of millions" of songs, but the Apple source you cite is titled "Celebrating 100 million songs".
  We chose to keep this as "tens of millions" to keep general as this line is a general comment on all streaming platforms.