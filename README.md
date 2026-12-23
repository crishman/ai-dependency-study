# AI and Software Dependencies. Evidence from Open-Source Projects

**AI Dependency Study** · Technical report · Version 1.0.0 · 2026-12-23

[Read the report](REPORT.md) · [Methods](METHODS.md) · [AI contributions](AI-USAGE.md) · [Data dictionary](data/README.md)

In [xkcd #2347, “Dependency”](https://xkcd.com/2347/), modern digital infrastructure rests on a project maintained since 2003 by one person in Nebraska. What changes when developers have coding agents?

## Abstract

This qualitative study examines whether AI changes how software teams choose, replace and maintain libraries. The core collection comprises 80 deliberately selected case histories from 57 repositories. Separate analyses trace architectural proposals, releases and claims by AI companies. Engineers directed large migrations to Rust while delegating parts of the work to coding agents. At GitHub, agents could proceed without approval at every step. Some teams replaced libraries with local code, while others adopted packages or restored a library for one platform. Removing a build entry could leave an interface or borrowed implementation in place. Crediting an agent for a change does not identify who chose the architecture. A review of 20 architectural proposals found no documented case in which a team chose a library because it expected AI to make switching easier later. Of the 20 original descriptions, nine were available with text, three were blank and eight could not be recovered. The evidence cannot establish an industry-wide trend or a reduction in total migration costs. OpenAI Codex conducted the study almost entirely on its own under human direction, including an assessment of OpenAI's own claims. Claude Code provided targeted second opinions.

| Research question | Finding |
|---|---|
| Has AI made teams more likely to write their own code instead of adopting a library? | The evidence cannot establish a change in frequency. Teams used agents both to replace libraries with in-house code and to replace custom implementations with packages. |
| Has AI made it cheaper to switch libraries? | Teams completed several migrations. Comparable figures for migration, verification and ongoing maintenance were unavailable. |
| Are teams more willing to adopt a library because they expect AI to make it easy to replace later? | No proposal documented a team choosing a library for this reason. Of the 20 original descriptions, nine were available with text, three were blank and eight could not be recovered. |

## Who assessed the AI companies' claims?

**OpenAI Codex (Astra 6.3) conducted the research almost entirely on its own**, from source selection and annotation to analysis and writing. This included assessing claims by its developer, OpenAI. Claude Code (Claude Opus 5.5) provided second opinions on selected questions. Project initiator [crishman](https://github.com/crishman) posed the questions, directed the search and challenged interpretations. The initiator supplied the model versions. Astra 6.3, Opus 5.5 and Fable 5.2 reviewed the English draft independently in separate sessions. The initiator chose which edits to accept. The study received no external academic peer review.

## What remains when a library disappears from the build?

Bun removed 14 entries from a list of external build components. Calls to `mi_malloc` survived, and the Bun team now maintains the code that allocates memory. AetherSDR added DeepFist as an optional Morse code decoder, disabled by default.

## Check a finding

1. Find S04 in the [core collection](data/series7.csv). In the [SensESP pull request](https://github.com/SignalK/SensESP/pull/837), check which part of FastLED was replaced and what the Claude Code credit establishes.
2. Compare [Bun's source notes and code links](data/bun16.csv) with the [DeepFist and uzi histories](data/experience.csv). These cases were considered separately from the core 80.
3. Download the repository and run `python3 tools/check.py` from its root with Python 3.9 or later. The offline checker uses only the standard library. It checks tables, annotations, internal links and counts. External sources still require inspection.

Download and open [index.html](index.html) locally to search all 135 cards. Select **Domain case studies** for the [17 project cards](data/domains.csv) from section 05. They cover seven domains and overlap with other collections. The core collection still contains 80 histories. On GitHub, read the [Markdown report](REPORT.md). Its [source index](data/references.csv) contains 133 citations organized by section.

## Citation and corrections

AI Dependency Study. *AI and Software Dependencies. Evidence from Open-Source Projects*. Technical report, version 1.0.0, 2026-12-23. Include a link to the release or commit used. [Citation metadata](CITATION.cff) credits the project. [AI contributions](AI-USAGE.md) describes the roles of crishman, Codex and Claude.

To suggest a correction, open an issue with the line number or case ID, a dated source link and the proposed change. Indicate whether the evidence was available at the cutoff. Please distinguish later events from corrections.

## Reuse

The project's original text, data compilation and annotations are available under CC BY 4.0. The project's software, including the checker and the HTML viewer code, is available under MIT. Third-party material retains its own terms. See [license terms and attribution](LICENSE.md).
