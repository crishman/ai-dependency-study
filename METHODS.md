# Methods and limits of inference

[Report](REPORT.md) · [AI contributions](AI-USAGE.md) · [Data dictionary](data/README.md)

This qualitative study compares how teams make decisions. Its unit of analysis is the history of a decision, sometimes spanning several changes. The aim is to identify mechanisms and check public claims against accessible cases. Counts from this purposive selection cannot establish industry prevalence. Estimating the effect of AI would require comparable groups, which the study could not assemble.

## Reading the evidence

For each case Codex looked for the original requirement, alternatives, discussion of the choice, accepted code and evidence in a release. Coverage varies by case. Dated statements preceding the decision, specific revisions, tests and distribution files took priority. Three questions guided the review.

- Who proposed the option, who approved it and who implemented it? An agent credit on a pull request documents reported participation. Attributing the architectural choice requires separate evidence.
- What changed on the execution path under review? A manifest entry may remain for another use. Removing an entry can mean moving code into the source tree.
- What was known before the decision? Connecting adoption to the expectation of an easier AI-assisted exit requires a dated argument before the choice and evidence it influenced that choice. Ease of integration or technical replaceability alone is insufficient.

For C and C++, the original protocol took account of [Tang et al.](https://arxiv.org/pdf/2209.02575) on how often dependencies appear in build files. The case studies compared build entries with call sites and source code at specific revisions. This distinguishes removal from a build from the continued use of code or interfaces.

The core series includes events before 2026-12-22 00:00 UTC. The DeepFist and uzi search covers 2026-06-23 through 2026-12-22 inclusive. Earlier material establishes prior experience and provenance. The analysis did not run projects locally or infer time, money or tokens from the size of changes.

## The core 80 cases

The [case register](data/series7.csv) covers 57 repositories. Cases within a project may be related. Each series has a different starting point and likelihood of detecting AI.

| Series | Selection | Limits |
|---|---|---|
| N · 40 feature requests | The [first six](evidence/first-selection.csv) came from a previously ranked reserve. N07–18 came from a deferred list. N19–40 were selected by requirement from the first result pages of queries Q2.21–25. See [N07–40](evidence/n-lock.csv). | Twenty requests each from 2023 and 2026. January dominates the earlier group. Status may have been visible and implementation had sometimes started. Changes within 90 days and later outcomes were recorded separately. |
| B · 20 library users | Following a maintenance announcement, the search targeted projects with a preceding revision, use in product code and signs of activity in the previous 180 days. See [selection](evidence/b-lock.csv) and [snapshots before and 90 days after](evidence/before-after.csv). | A project can have several reference dates. Commit titles were a proxy for activity. The exclusion log is incomplete. PCRE provides historical context. B20extra (bat) was added separately. One planned slot for other languages remained unfilled. |
| S · 20 transitions | The first three illustrate a reversal, consolidation and an unfinished replacement. [S04–20](evidence/s-lock.csv) came from targeted queries Q2.26–29 and Q3.54–57. | Some [queries](evidence/queries.csv) required a merge or the phrase “Claude Code”. The 19 merges and 15 AI mentions cannot estimate success or adoption rates. |

Additional [revision links](evidence/code.csv) cover selected cases. Commit timestamps can differ from branch integration dates. Presence in a tag does not establish the first release. The planned target of 60 mature projects could not be confirmed. Missing evidence of agent use cannot define a control group.

## Architectural proposals

The [search](evidence/search.jsonl) covered proposals opened from 2023-01-01 through 2026-12-21 inclusive. It targeted pull requests in dedicated repositories and issues or pull requests with ADR or RFC in the title elsewhere. The [index](evidence/index.csv) contains 4,506 distinct URLs from 66 of 76 specified repositories. Full texts were read selectively. Reserve query G was unused.

Codex selected [114 candidates](evidence/shortlist.txt) by title, including 15 outside the main vocabulary. Each round rotated across years and repositories, starting with earlier proposals. The [queue and exclusions](evidence/selection.csv) preserve the order. Three of the first 23 were excluded after reading. The remaining 91 were not assessed. Formats include RFCs, QEPs and OEPs. Only one document was explicitly called an ADR.

The [20 assessments](data/adr20.csv) distinguish opening text, actual outcome, expectations about later replacement and the role of AI. Public GitHub events accessed through [ClickHouse Playground](https://play.clickhouse.com/) yielded nine opening texts and three empty bodies. Eight events could not be recovered. Opening and decision dates differ. A rewritten description cannot reliably establish an earlier motive.

## Why the period comparison failed

The [reserve](evidence/reserve.csv) contained 42 requests. Codex paired each summer request with every autumn request from the same project, language and task family. Only 18 requests had a match under these initial rules. The table counts those requests and the [candidate pairs](data/pairs.csv) they produced.

| Project | Summer requests | Autumn requests | Candidate pairs | Maximum pairs without reuse |
|---|---:|---:|---:|---:|
| ClickHouse | 2 | 11 | 22 | 2 |
| Godot | 2 | 1 | 2 | 1 |
| Fluent Bit | 1 | 1 | 1 | 1 |
| **Total** | **5** | **13** | **25** | **4** |

Within each matching group, multiplying the two seasonal counts gives the number of candidate pairs. The smaller count sets the maximum if each request can appear only once. For ClickHouse, two summer requests therefore yielded 22 combinations but could support at most two comparisons without reuse.

The agents assessed all 25 combinations. Eligibility required agreement on all seven criteria. Both raters rejected every pair on the operation criterion alone. See [second assessment](AI-USAGE.md). These data cannot establish a change in frequency.

## Additional case studies

Bun allowed all 16 claimed replacements to be checked against release source. The analysis considered the relationship to a model provider after Anthropic's acquisition and looked for evidence of derivation in every case. Ownership alone does not establish instructions from the owner. The seven domain studies and a second look at 14 episodes involving agent authority used purposive selection with some outcomes already known. They do not increase the core count of 80.

### Prior experience in DeepFist and uzi

The search examined claims of inexperience alongside evidence of downstream use. The two closest cases are presented separately. Self-assessments apply to the skills named by the author. Gaps in a public biography leave experience unknown.

[Two GitHub searches](evidence/prior-queries.csv) identified merged pull requests by login. The [contribution list](evidence/prior-contributions.csv) covers merges before the specified UTC date in repositories outside the author's personal account. For n9bc the cutoff was the first DeepFist record (2026-07-11). For vtmocanu it was the earliest known uzi issue imported from GitLab (2026-07-03). The internal start date at Metaminds is unknown. Separate account ownership cannot by itself establish team independence. Direct commits, other accounts and other platforms fall outside this count.

## Reproducibility

From the repository root run `python3 tools/check.py`, or `py -3 tools/check.py` on Windows. Python 3.9 or newer suffices, with no network or third-party packages. The script recomputes groups and agreement, rebuilds the proposal queue from the frozen shortlist and checks links, cards and checksums.

GitHub search results change. The release includes frozen results, selected queries and links to original evidence. Full response caches, every exclusion reason and original conversations are unavailable in the bundle. The checker does not fetch external URLs or verify interpretations. Some links point to mutable pages.

The presentation draws on [ACM SIGSOFT guidance for repository mining](https://github.com/acmsigsoft/EmpiricalStandards/blob/master/docs/standards/RepositoryMining.md) and [SIGCSE Virtual 2026 guidance on AI disclosure](https://sigcsevirtual.acm.org/info/policies-on-generative-ai,-llms,-and-related-tools). This is an independent technical report. It claims no certification or full compliance with conference requirements.
