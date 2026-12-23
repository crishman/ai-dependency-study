# Data dictionary

[Report](../REPORT.md) · [Selection methods](../METHODS.md) · [AI contributions](../AI-USAGE.md)

The tables use comma-separated UTF-8, some with a byte order mark. Dates use UTC where the source provides a time zone. Blank fields indicate that a value or relationship was not recorded in that table. The value `unknown` means insufficient evidence. The value `no` records a negative judgment on the specific criterion.

## Core collection

Each row in [series7.csv](series7.csv) is a case history. The `id` links it to lists in [evidence](../evidence/). The selection language is `stratum`, the repository is `repo` and the reference date is `anchor`. The initial record appears in `source`, related material in `related` and known merge dates in `related_merge`. The interpretation appears in `observation`.

| Series | Values of state |
|---|---|
| N | `linked` related change within 90 days, `partial` part of the request, `late` later change, `existing` or `existing_route` prior capability or path, `duplicate` duplicate request, `declined` rejected, `unknown` outcome unconfirmed |
| B | `retained` path preserved, `switch` moved to another package, `mixed` both used |
| S | `merged` accepted, `merged_dev` merged into development, `open` still open at cutoff |

The `ai` field describes evidence such as Claude Code mentions, pull request or commit credits and session links. The value `downstream_use_of_Codex_authored_component` refers to an incorporated component. This field does not measure authority or share of work.

## Other tables

| File | Unit and key fields |
|---|---|
| [domains.csv](domains.csv) | D01–D17 cover the projects discussed in section 05. Each card records the domain, project, decision, evidence of AI involvement and a section anchor in index.html. Each numbered label pairs with a source URL. Two cards can describe different roles in one integration, as with Loom and Spindle. These cards do not increase the core count of 80. |
| [adr20.csv](adr20.csv) | One proposal. The pre-exclusion order is `rank`. The opening body in `archive` can be text, empty or missing. The fields `forecast`, `influence` and `ai_exit` assess expectations of future replacement, influence on the decision and AI's role in that future switch. The field `ai_role` can refer to other work. See `result` and `assessment` for interpretation. |
| [bun16.csv](bun16.csv) | One component in Bun's announcement. The previous path is `old_build_key`. Both inline and webkit lay outside the build list. The field `explicit_derivation` records whether authors identified the source of the implementation, portions of it or parsing rules. |
| [experience.csv](experience.csv) | X01 and X02. Prior experience, adoption, agent role, limitations and five source links per project. |
| [port.csv](port.csv) and [versions.csv](versions.csv) | Four file comparisons with original hashes and ten project version records. The report explains the adjustment for include paths. |
| [pairs.csv](pairs.csv) | One pair of requests. The fields `summer` and `autumn` link to [requirements](../evidence/fragments.csv). The criteria in order are operation, implementation boundary, platforms, prior stack, freedom to choose, independence from repeats and masking of outcomes. The field `basis` contains the reasons. |
| [references.csv](references.csv) | One report citation. The fields `section`, `label` and `url` give heading, link text and destination. Cards and supporting documents have their own links. |

Each [prior contribution](../evidence/prior-contributions.csv) is a merged pull request. In the [query log](../evidence/prior-queries.csv), `hits` is the count before exclusions. Events on or after `cutoff_exclusive` were excluded.

In the [selection records](../evidence/), names ending in `-lock` identify frozen groups. The file `before-after.csv` gives file observation points. In `code.csv`, `first_lines` contains matching line numbers. Pattern matches guide inspection. In [agreement.csv](../evidence/agreement.csv), `agree` includes `both_unknown`. Row counts can differ from project counts.
