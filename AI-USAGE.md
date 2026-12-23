# How AI contributed to the study

[Report](REPORT.md) · [Methods](METHODS.md) · [Data dictionary](data/README.md)

**Codex conducted the research almost entirely on its own.** The initiator decided what to investigate, challenged interpretations and redirected the search. Between those decisions Codex selected sources, compared evidence and drafted findings. It sought second opinions from Claude on particular questions. The description of autonomy reflects the division of work. No time shares or percentages were measured.

| Contributor | Responsibilities |
|---|---|
| OpenAI Codex (Astra 6.3) | Developed the method, located and selected sources, reconstructed decisions, annotated cases, wrote verification code, interpreted results and prepared the report and repository materials. |
| Claude Code (Claude Opus 5.5) | Provided second opinions on methods and individual cases on request. Independently rated requirements and pairs in one preparatory exercise. Did not repeat the entire review. |
| crishman | Initiated the study, posed the questions, directed the search, challenged conclusions, required evidence from real projects, expanded the ownership criterion to include corporate acquisitions and proposed a closer look at the backgrounds of the DeepFist and uzi developers. |

The initiator supplied the model designations during publication preparation on 2026-12-23. There is no complete log of model identifiers, settings or session changes. These designations cover research and editorial review. Agent names in the cases come from the projects themselves. Human direction does not imply line-by-line verification of every source by the initiator. There was no external academic peer review.

## Translation and editorial review

Codex (Astra 6.3) translated the working materials into English. Three separate sessions using Opus 5.5, Fable 5.2 and Astra 6.3 reviewed the same English draft. Each returned its assessment before reading the other two reviews. All three reviewers had seen earlier drafts. Opus 5.5 had also contributed second opinions during the research, and Astra 6.3 was the primary research model.

The reviews covered wording, internal consistency and selected passages of the translation. They did not independently verify every source or replicate the study. The project initiator, crishman, decided which edits to accept.

## Where the second opinion can be checked

Codex prepared [18 anonymized descriptions](evidence/fragments.csv) and knew the mapping and some dates. Claude received the descriptions without outcomes, then the pair list, comparison rules and information about repeated requests. Claude rated them separately. The first rater also prepared the material, limiting blinding.

| Question | Agreement | Interpretation |
|---|---|---|
| Did both requests involve the same operation? | 25 of 25 pairs | Both answered no throughout. The pairs could not support a comparison of library choices over time. |
| Were platform conditions comparable? | 25 of 25 pairs | Both answered unknown throughout. Platform equivalence could not be established. |
| Could the implementer choose the technology? | 1 of 18 requests | The only agreement was unknown. The agents interpreted the distinction between technical feasibility and authority differently. |

[Codex ratings](evidence/pairs-codex.csv) · [Claude ratings](evidence/pairs-claude.csv) · [Agreement by criterion](evidence/agreement.csv) · [Individual choice ratings](evidence/freedom.csv)

In the [final pairs](data/pairs.csv), each disputed field became `unknown`. ClickHouse accounted for 13 of the 18 requests and 22 of the 25 pairs. [At most four pairs](METHODS.md) could be formed across all projects without reusing a request. Agreement describes this exercise alone. It cannot establish either agent's accuracy or the reliability of other sections.

## Where errors remain possible

Both tools could misread the same linked pull request, miss an objection or mistake a later explanation for a prior motive. Codex assessed claims by its developer, OpenAI. Claude, developed by Anthropic, which owns Bun, provided second opinions on selected cases. The report distinguishes what public artifacts establish from what teams report. The review of vendor claims was not independent of the vendors.

The repository includes search queries, selection rules, assessments, reasons and links to primary material. It omits full conversations and complete page snapshots. Counts can be recalculated from the published data. Repeating the analysis may yield different interpretations.

The English edition translates the working notes, including the anonymized requirements and the agents' written explanations. The published ratings, identifiers, dates and source links retain their original values. The translations preserve the original judgments.
