# Centralized Star History

This repository stores star-history data for Enoogo's public repositories.

The scheduled workflow writes only to the data branch. It does not commit to
the main branch and it does not modify the source repositories. Source
repositories display charts from this branch with raw GitHub URLs. New public
repositories are discovered automatically on later runs.

Each tracked repository has three files under data/<repository>/.

- star-history.csv stores UTC observations.
- star-history.svg is the light chart.
- star-history-dark.svg is the dark chart.

The first observation uses the current GitHub star timestamps when available.
It is marked as estimated because stars removed before setup cannot be
recovered. Later observations are measured total counts. A missing day is
shown as a dashed gap.
