# AI and Software Dependencies. Evidence from Open-Source Projects

Technical report · Version 1.0.0 · 2026-12-23

| Research question | Finding |
|---|---|
| Has AI made teams more likely to write their own code instead of adopting a library? | The evidence cannot establish a change in frequency. Teams used agents both to replace libraries with in-house code and to replace custom implementations with packages. |
| Has AI made it cheaper to switch libraries? | Teams completed several migrations. Comparable figures for migration, verification and ongoing maintenance were unavailable. |
| Are teams more willing to adopt a library because they expect AI to make it easy to replace later? | No proposal documented a team choosing a library for this reason. Of the 20 original descriptions, nine were available with text, three were blank and eight could not be recovered. |

This qualitative study traces how teams make decisions in open-source projects. The core collection contains 80 case histories from 57 repositories. The cases were selected deliberately to examine how decisions unfolded. They cannot establish how often teams make these choices across the industry.

[Related research](#related-research) examines the dependencies agents add, why teams switch libraries and how engineers estimate time savings during migrations. The third question concerns an earlier point in the process. Did the prospect of an easy exit influence the decision to adopt the library in the first place?

Architectural proposals, replacements in Bun and the thematic case studies were examined separately. These collections overlap and their counts cannot be added together. Where the record makes no mention of AI, its role remains unknown.

Engineers at Ladybird, Bun and GitHub described how they directed large migrations to Rust with help from coding agents. Following one function through to a release helps establish what happened to a dependency. **Who chose the implementation? Whose code runs? Who is responsible for fixes now?**

OpenAI Codex (Astra 6.3) conducted the research almost entirely on its own, from finding sources to writing the report. This included assessing claims by its own developer, OpenAI. Claude Code (Claude Opus 5.5) provided second opinions on selected questions. Project initiator crishman posed the questions, directed the search and challenged interpretations. Model versions were supplied by the initiator. Astra 6.3, Opus 5.5 and Fable 5.2 reviewed the English draft independently in separate sessions. The initiator chose which edits to accept. The study received no external academic peer review. [AI contributions](AI-USAGE.md) · [Methods](METHODS.md) · [Project overview](README.md)

[Searchable HTML edition (download and open locally)](index.html) · [80 cases](data/series7.csv) · [20 proposals](data/adr20.csv) · [16 Bun components](data/bun16.csv) · [DeepFist and uzi](data/experience.csv)

## 01 · How teams made decisions

### Build or adopt a library?

[SensESP](https://github.com/SignalK/SensESP/pull/837) replaced FastLED with a small CRGB implementation covering the color operations it needed. In [atar](https://github.com/inertialabsxyz/atar/pull/2), two custom encoders [gave way to packages](https://github.com/inertialabsxyz/atar/pull/3), base64 and bs58. Both histories credit Claude Code. Neither credit identifies who proposed the switch.

### What a migration costs

OpenMS set a [goal of building pyOpenMS without Qt](https://github.com/OpenMS/OpenMS/issues/6162) in 2022. The eight pull requests examined here all credit Claude Code. OpenMS merged them into the develop branch in March 2026 as part of a single migration. The user interface retained Qt.

On March 5 the team replaced several uses of Qt with [standard C++ regular expressions and file streams (#8840)](https://github.com/OpenMS/OpenMS/pull/8840). It moved [networking to libcurl (#8841)](https://github.com/OpenMS/OpenMS/pull/8841) on March 7 and [JSON handling in OMSFileLoad to nlohmann/json (#8936)](https://github.com/OpenMS/OpenMS/pull/8936) on March 18. OpenMS already used nlohmann/json elsewhere.

On March 19 the team adopted [std::chrono for dates and times (#8937)](https://github.com/OpenMS/OpenMS/pull/8937), [std::filesystem for file operations (#8938)](https://github.com/OpenMS/OpenMS/pull/8938) and [Boost.Process for launching programs (#8939)](https://github.com/OpenMS/OpenMS/pull/8939). On March 20 it changed [the string API (#8940)](https://github.com/OpenMS/OpenMS/pull/8940), then [adapted callers and removed the core library’s link to Qt (#8965)](https://github.com/OpenMS/OpenMS/pull/8965).

The record shows who maintains the resulting code and which obligations remain. It provides no comparable accounting of the work involved in migration, verification and subsequent maintenance. Merge dates and line counts cannot supply that information.

### Did the prospect of an easier exit matter?

Two pieces of evidence would establish this motive in a single case. Before adoption, a participant explicitly argues that AI will make the library easier to replace. The team then relies on that argument in making its choice.

Of 20 proposals, [Bazel](https://github.com/bazelbuild/proposals/pull/402) came closest. The author planned to keep the Starlark interface stable across a change of execution engine. In the [discussion](https://github.com/bazelbuild/bazel/discussions/25537#discussioncomment-12539058), another participant proposed starting with an external tool and moving to Chicory later. That was a different option with the migration running in the opposite direction. Neither argument invoked AI. Nine proposals had recoverable opening text, three opened with an empty body and eight original versions were unavailable. Private motives remain unknown.

## 02 · Testing claims by AI companies

The review examined what each team changed in its product and how it explained its choice. Available evidence varied from release source code for Bun to published packages for Copilot. For OpenAI, the main source was the team's account of an internal product.

### Bun · replacements in a release

The [Bun 1.5 release notes](https://bun.com/blog/release-notes/bun-v1.5.0) listed 16 replacements. Each could be matched to a merged change crediting Claude Code and to code in the release. In 13 cases the authors identified an implementation, parts of it or parsing rules derived from the previous library. The provenance of the remaining three implementations is less clear.

The [Bun 1.4 build list of external components](https://github.com/oven-sh/bun/blob/bun-v1.4.0/scripts/build/deps/index.ts) had 24 entries. [Version 1.5](https://github.com/oven-sh/bun/blob/bun-v1.5.0/scripts/build/deps/index.ts) had ten. Of the 16 announced replacements, 14 correspond to entries removed from this list. The two others had always followed different routes. Bun already included the llhttp source in its tree and received ICU through WebKit.

**For 11 of the 14 removed entries, the authors explicitly acknowledged reusing code or rules from the previous library.** No such statement surfaced for HdrHistogram, mimalloc or libuv. This leaves the origin of those implementations open. The interface is easier to trace in the case of mimalloc. [The mi_malloc call survived](https://github.com/oven-sh/bun/blob/bun-v1.5.0/src/malloc/capi.rs#L111-L115), and the Bun team now maintains the implementation. Removing a build entry alone cannot establish that a project has left the technology behind.

One team made all 16 replacements. [Anthropic acquired Bun](https://www.anthropic.com/news/anthropic-acquires-bun-as-claude-code-reaches-usd1b-milestone) when Claude Code already depended on it. The history shows [adaptations to bunx for Claude](https://github.com/oven-sh/bun/pull/29428) and [compiler checks using Claude Code](https://github.com/oven-sh/bun/pull/45631). It does not establish whether the owner directed the replacement of particular libraries.

[Bun's founder described](https://bun.com/blog/bun-in-rust) how a model's output influenced his decision to port the project from Zig to Rust. He also reported checking the agents’ reviews and comparing Rust code with the original Zig code himself. Each decision to retire a library requires separate evidence of the model's influence.

### GitHub Copilot · what shipped

[GitHub](https://github.blog/ai-and-ml/generative-ai/migrating-the-github-copilot-runtime-to-rust-using-copilot/) reported removing about 60 npm dependencies during the Copilot runtime migration and replacing five with in-house code. Published packages reveal part of the change. One module disappeared from the CLI distribution while still shipping with the SDK. The available manifests were insufficient to reconstruct the full list or confirm all five replacements.

In the same account, Stephen Toub described how he set the migration strategy and reviewed technical decisions. To port one file, session.ts, a coordinating agent split the work across 15 sessions. Each agent could proceed without approval at every step. The coordinating agent integrated the changes and resolved conflicts.

### OpenAI · a choice before adoption

[OpenAI](https://openai.com/index/harness-engineering/) describes writing a concurrency limiter with telemetry for an internal product. According to the author, the team preferred it to a ready-made solution such as p-limit. There is no evidence that the team used p-limit first and subsequently removed it. The same account describes the model gravitating toward an existing library, Zod, for input validation.

The author does not identify the product or link to the implementation or tests. The article alone cannot independently establish how the function works or which requirements it meets.

**What shipped is easier to verify than why it shipped.** In Bun the code that took over memory allocation is visible. Whether another team with access to the same model would have made the same choice remains open.

## 03 · Who shapes the architecture?

### ClickHouse and simdjson

In August 2026 a developer [specified when ClickHouse could return upstream](https://github.com/ClickHouse/ClickHouse/pull/114379#issuecomment-5258602189). By November the main project had incorporated both original fixes for parsing large numbers. ClickHouse [kept its fork](https://github.com/ClickHouse/simdjson/pull/11) for other purposes, including handling arbitrary bytes in strings and building on PowerPC. The reasons for keeping the fork had changed.

In a discussion about invalid UTF-8, developer [Avogar proposed two options](https://github.com/ClickHouse/ClickHouse/pull/115660#issuecomment-5361485868) — change simdjson or escape bytes before parsing. [Alexey Milovidov favored changing simdjson](https://github.com/ClickHouse/ClickHouse/pull/115660#issuecomment-5362167625). Only then did [the ClickHouse AI agent](https://clickhouse.com/blog/meet-groeneai-our-autonomous-contributor-to-clickhouse) GroeneAI [point out the convenience of the existing fork](https://github.com/ClickHouse/ClickHouse/pull/115660#issuecomment-5362299495).

In that comment the agent argued for an option already on the table. Its influence on the final decision is unknown. The agent clarified the scope, prepared changes and [ported the patch between versions](https://github.com/ClickHouse/simdjson/pull/9). A simdjson maintainer [declined the upstream change](https://github.com/simdjson/simdjson/pull/2907#issuecomment-6427527884).

### Who proposed, decided and verified?

In Kiln a user specified the physics options to compare. [An agent recommended Box2D](https://github.com/SeoJunLee-code/kiln/blob/6c08ecafe9e450e60eae89c0ad20bea1a4bd6102/HANDOFF.md#L34-L40), [the record credits the user with making it the default](https://github.com/SeoJunLee-code/kiln/blob/2a849e55ab5b1d96032e1201ba21eeddb31eaacd/HANDOFF.md#L23) and [Claude implemented the decision](https://github.com/SeoJunLee-code/kiln/pull/284). For Box3D, [the coordinator chose a single-threaded build](https://github.com/SeoJunLee-code/kiln/pull/289) on its own. The public history contains an agent's account of user approval. The original exchange with the user is unavailable.

## 04 · What the developers knew and what they delegated

Senko Rašić [says he does not read Rust](https://blog.senko.net/ai-is-building-me-a-web-browser). While building the SWB browser, he [left the language choice to the agent](https://github.com/senko/swb/blob/07126da0a562bb5a753913ed7d87fb34e4bdae42/docs/adr/0002-language-rust.md#L8-L29) and [tested the browser on websites](https://github.com/senko/swb/blob/605402dc68366d3695fd9d5d7c819740b6e5a0e5/docs/devlog.md#L203-L208). For video playback he was on familiar ground. Rašić had [used FFmpeg in 2014](https://github.com/senko/python-video-converter/blob/0cad6b0ec16e345da56f36f06b7a19bc5278d117/README.md#L7-L10). The [SWB decision record](https://github.com/senko/swb/blob/605402dc68366d3695fd9d5d7c819740b6e5a0e5/docs/adr/0047-media-playback.md#L905-L918) says he approved FFmpeg. Who first suggested it remains unknown. In another project, the SAT terminal, he [specified libghostty in advance](https://github.com/senko/sat/blob/d7bfa57ab374f3cc5f7d2b90de380f632142eb2e/docs/adr/0003-terminal-engine.md#L5-L35).

[Andreas Kling](https://ladybird.org/posts/fork/) had a reference implementation when porting part of Ladybird. He [directed the port and required byte-for-byte agreement](https://ladybird.org/posts/adopting-rust/). The task itself may explain the different approaches to verification. Kling could compare two implementations. Rašić could check whether the sites he needed worked in a new browser.

### Who else builds technology that others adopt?

Selecting cases around library decisions can overlook people who used AI to create their first library or tool. Did any of them build something that another project came to rely on?

A separate search covered six months, from 2026-06-23 through 2026-12-22 inclusive. It looked for people with no prior experience building a particular kind of technology who used AI to create a component that entered an independent product within that period. The review covered authors' accounts and releases of the consuming projects. DeepFist and uzi came closest.

### DeepFist · a radio amateur builds a Morse code decoder

In his [account of taking up amateur radio](https://github.com/n9bc/n9bc.github.io/blob/157ea8d5ecb4353377406ce1aec7bd29a5f23f7b/about.html), Brent Crier (N9BC) counts himself among “software people”. On 2026-07-11 he [outlined the project before the training code appeared](https://github.com/n9bc/DeepFist/blob/7538fdd237a2d1954bd6729d7fa7c4fc7aff91d5/README.md#L10-L31). Its goal was to decode Morse code even with weak signals. Crier planned from the outset to make the model embeddable. He attributed the decision to write his own implementation to the AGPL license of the predecessor, DeepCW.

Claude received co-author credit for [synthetic data preparation](https://github.com/n9bc/DeepFist/commit/5c63f6fcecf543138c9796ab42ce5f56e283c4c4) and [streaming decoding](https://github.com/n9bc/DeepFist/commit/28a3d354b4863786f8ea990f3894711d0bccb8b4). Who selected the network architecture and whether Crier had trained neural networks before DeepFist remain unknown.

In September AetherSDR [added optional DeepFist support, disabled by default](https://github.com/aethersdr/AetherSDR/blob/e944ec491daee9b7fa43437c447dafe562eee165/docs/deepfist-cw-backend.md#L27-L39). In October builds with ONNX Runtime [could load the model](https://github.com/aethersdr/AetherSDR/blob/86e90afceaa145ca6a86cb713dd8076fd0dea059/docs/deepfist-cw-backend.md#L28-L39). In November an AetherSDR developer [connected its output to the live contacts list](https://github.com/aethersdr/AetherSDR/pull/7226) and demonstrated it on a radio. [The feature remained in December](https://github.com/aethersdr/AetherSDR/blob/9040a4dd24d1992db8e7cf571ea8d20133d108a9/docs/deepfist-cw-backend.md#L22-L28). AetherSDR supports three decoders and [still defaults to ggmorse](https://github.com/aethersdr/AetherSDR/blob/9040a4dd24d1992db8e7cf571ea8d20133d108a9/docs/deepfist-cw-backend.md#L1-L11).

AetherSDR receives [model weights](https://github.com/aethersdr/AetherSDR/blob/9040a4dd24d1992db8e7cf571ea8d20133d108a9/src/core/CwModelAssets.cpp#L26-L35) from DeepFist and [four C++ helpers via Lyra-SDR](https://github.com/aethersdr/AetherSDR/blob/9040a4dd24d1992db8e7cf571ea8d20133d108a9/third_party/deepfist/README.md#L1-L5). In the versions examined, only the include paths differed. Crier contributed to [Lyra-SDR](https://github.com/N8SDR1/Lyra-SDR-cpp/blob/fdb1120dba68e8876dbe61f66ce4a4f278760265/CREDITS.md#L144-L151). AetherSDR provides the evidence of independent adoption.

### uzi · an operations engineer automates issue handling

[Vlad Mocanu](https://hai.wxs.ro/ai-stuff/co-authored-with-ai/) spent several years operating Linux and Kubernetes systems. He doubted he could write code on his own that he would feel confident submitting to another project's maintainers.

According to [Mocanu's account](https://hai.wxs.ro/ai-stuff/uzi-dark-factory/), uzi began as a research initiative at Metaminds. He continued working on it both on and off the clock. The platform turns an issue into a plan and, after approval, runs agents and opens a pull request. Mocanu sets tasks and checks results, including when developing uzi itself.

[The earliest issue imported from GitLab](https://github.com/vtmocanu/uzi/issues/1) dates to 2026-07-03. A [public snapshot](https://github.com/vtmocanu/uzi/commit/5605997770ad952f116f070b9b9f173c0af4adb4) appeared in August. By October other users were [running jobs on their own infrastructure](https://github.com/vtmocanu/uzi/issues/3915). Another developer [decoupled issue tracking from source hosting](https://github.com/vtmocanu/uzi/pull/4175). In the [December version](https://github.com/vtmocanu/uzi/releases/tag/v0.88.0-rc.4), [YouTrack](https://github.com/vtmocanu/uzi/blob/72b6e7127cb09b36f900d7ef2096303062aac713/api/internal/issuetracker/youtrack.go#L46-L54) and [Asana](https://github.com/vtmocanu/uzi/blob/72b6e7127cb09b36f900d7ef2096303062aac713/api/internal/issuetracker/asana.go#L53-L62) implement the common interface.

These are instances of using and extending uzi. The search did not identify a separate released product that relied on it. [One candidate](https://github.com/productowner-ro/uzi-fork/pull/5) turned out to be a documentation change in a fork of uzi itself.

### Prior experience

In the days before the first DeepFist record, SDRLoggerPlus accepted nine contributions from Crier. One [added the day-night boundary to a 3D globe](https://github.com/N8SDR1/SDRLoggerPlus/commit/67e6d92d28a1844ab0ad99312a927d2adae19bad). Before the earliest known uzi issue, Mocanu had 11 accepted contributions across six external repositories. It is unclear which contributions predated the internal start of uzi.

Earlier changes by [Crier](https://github.com/N8SDR1/SDRLoggerPlus/pull/5) and [Mocanu](https://github.com/gianlucam76/k8s-cleaner/pull/556) already mentioned Claude Code. Their contributions establish that both had participated in software development. The record cannot show how much code either could have written unaided.

Crier specified signal reception and model distribution requirements in advance. Mocanu understood the workflow he was automating. Both produced something useful to others. Neither case establishes the minimum programming skills needed to build and maintain such technology.

**How far can a domain specialist go by specifying requirements, delegating implementation to AI and verifying the result? At what point does the specialist need deep software engineering expertise?**

## 05 · How dependencies changed across seven domains

What changes when a team switches libraries or writes its own code? Some projects kept a library for one platform. Others brought part of its source into their own tree. Each case separates the work delegated to AI from the question of who proposed the technical approach.

| Domain | What changed | Evidence of AI involvement |
|---|---|---|
| Model training | Modal added a second engine and kept the old default. | Training interface and optimizer state in Loom. |
| Terminals | Ghostty kept Sparkle. Neovim switched engines. agterm patched its dependencies. Zellij replaced the parser for terminal control sequences on its server. | Ghostty’s update UI, tests for bugs found in Rex, four Neovim commits and one agterm patch. Unknown for Zellij’s parser. |
| Graphics | NoGraphicsAPI dropped SDL3 from Linux examples. tvox kept it. | Both changes to the examples credit Codex. In tvox the only clue is a branch name. |
| Local inference | DwarfStar copied parts of llama.cpp. Ollama returned to an existing server. | Claude received credit for the DwarfStar import. Its role in Ollama's decision is unknown. |
| Browsers | FastRender retained Taffy. SWB adapted code from Chromium. | Instructions to agents and work on LibJS in Ladybird. |
| Game physics | Concerto restored its previous library for one platform. | Claude contributed to both transitions and the plan for the return. |
| Data parsing | Two versions of fast_float reached ClickHouse. | Claude Code helped implement number parsing in simdjson. |

### Model training · Modal

**Building Loom gave Modal a second way to train models.** The team [integrated its new engine](https://github.com/modal-labs/spindle/pull/511) into Spindle, a tool for launching training jobs. Support shipped in [version 0.1.17](https://github.com/modal-labs/spindle/releases/tag/v0.1.17). When both options fit the job, Spindle still defaulted to Miles and Megatron. Modal develops both Spindle and Loom. This release demonstrates internal adoption. Demand from other teams remains unknown.

**AI involvement.** Claude Code received credit for the [Trainer interface](https://github.com/modal-labs/loom/pull/21) and [saving optimizer state](https://github.com/modal-labs/loom/pull/22). Spindle calls Trainer during training. These changes do not identify who proposed adopting Loom in Spindle.

### Terminals · Ghostty, Neovim, Rex, agterm and Zellij

**Ghostty kept its update library. Neovim replaced the engine behind its embedded terminal.** For macOS updates in Ghostty, [Mitchell Hashimoto](https://mitchellh.com/writing/non-trivial-vibing) asked an agent to build a UI on top of the existing Sparkle integration. Neovim's [switch from libvterm to libghostty-vt](https://github.com/neovim/neovim/pull/43184) landed on the main branch after version 0.13.0. A release containing the switch could not be confirmed by 2026-12-22.

**AI involvement.** Four Neovim commits are marked AI-assisted. They do not identify who proposed the switch. Another terminal, [Rex, uses libghostty](https://www.superlogical.com/rex). An upgrade in Rex exposed two bugs. In the [Ghostty fixes](https://github.com/ghostty-org/ghostty/pull/15134), Hashimoto credited Opus with helping write tests. No public Rex client source was available to assess AI's role in developing the client.

**agterm maintained local patches to Ghostty and zmx.** The macOS build for agterm 0.48.0 [pinned both dependencies to specific revisions](https://github.com/umputun/agterm/blob/v0.48.0/scripts/setup.sh#L19-L21). Ghostty handles terminal emulation and zmx keeps sessions alive. The setup script applied [five patches](https://github.com/umputun/agterm/tree/v0.48.0/scripts/ghostty-patches) to [Ghostty](https://github.com/umputun/agterm/blob/v0.48.0/scripts/setup.sh#L130-L132) and [twelve](https://github.com/umputun/agterm/tree/v0.48.0/scripts/zmx-patches) to [zmx](https://github.com/umputun/agterm/blob/v0.48.0/scripts/setup.sh#L169-L171). A [local patch to Ghostty’s Metal shader](https://github.com/umputun/agterm/blob/v0.48.0/scripts/ghostty-patches/0005-min-contrast-opaque-background.patch) made it treat the theme background as opaque when calculating minimum text contrast in translucent windows.

**AI involvement.** Contributor bondarslavik credited Claude Code in the [pull request for the shader patch](https://github.com/umputun/agterm/pull/1171), which umputun merged. The project had used Ghostty [since at least version 0.10.0](https://github.com/umputun/agterm/blob/v0.10.0/agterm/Ghostty/GhosttyApp.swift#L126). The credit does not establish who chose Ghostty.

**Zellij replaced the parser for terminal control sequences on its server.** The server switched from [vte in 0.45.1](https://github.com/zellij-org/zellij/blob/v0.45.1/zellij-server/src/panes/terminal_pane.rs#L140) to [Zellij’s own parser](https://github.com/zellij-org/zellij/blob/v0.46.0/zellij-server/src/vt_parser.rs#L248-L279) in [0.46.0](https://github.com/zellij-org/zellij/blob/v0.46.0/zellij-server/src/panes/terminal_pane.rs#L141). The maintainer made the change as part of a [series aimed at faster output and scrolling](https://github.com/zellij-org/zellij/pull/5815). The reported speedup covered the entire series.

In 0.46.1 the [server still fed bytes to the new parser](https://github.com/zellij-org/zellij/blob/v0.46.1/zellij-server/src/panes/terminal_pane.rs#L258). Cargo.lock still listed two versions of vte, one through [alacritty_terminal](https://github.com/zellij-org/zellij/blob/v0.46.1/Cargo.lock#L67-L88) and another through [strip-ansi-escapes](https://github.com/zellij-org/zellij/blob/v0.46.1/Cargo.lock#L4664-L4671). Zellij’s [graphical client](https://github.com/zellij-org/zellij/pull/5652) used alacritty_terminal as a [development dependency](https://github.com/zellij-org/zellij/blob/v0.46.1/zellij-terminal/Cargo.toml#L76-L77) to [compare screen contents in tests](https://github.com/zellij-org/zellij/blob/v0.46.1/zellij-terminal/src/testing/differential.rs#L563-L571). The lockfile alone cannot identify which parser handles the server’s input.

**AI involvement.** Neither the pull request for the parser change nor its [eight commit messages](https://github.com/zellij-org/zellij/pull/5815/commits) explicitly credited AI. Whether AI helped replace the parser remains unknown. A separate plugin fix illustrates the limits of a search confined to the main branch. Its [pull request description](https://github.com/zellij-org/zellij/pull/5178) credited Claude Code, but the [commit on the main branch](https://github.com/zellij-org/zellij/commit/f7c59bbdd082d8ddec81680286361c1b2020672e) omitted that credit.

### Graphics · NoGraphicsAPI and tvox

**NoGraphicsAPI changed window handling. The change in tvox concerned rendering.** For Linux examples and a frame output test, the NoGraphicsAPI developer [added SDL3](https://github.com/sebbbi/NoGraphicsAPI/commit/f45c288a9eeee0be9c53e1d2453de802f29d391a) and then [switched to using Wayland and X11 directly](https://github.com/sebbbi/NoGraphicsAPI/commit/903f80d5beea1f3ebdc71e02b275d886492080f0). The Vulkan core stayed intact. The author of tvox [replaced custom Metal rendering code with NoGraphicsAPI](https://github.com/tonadr1022/tvox/pull/1) and [kept SDL3](https://github.com/tonadr1022/tvox/blob/37ba00f590a87adbe187415bc66996eee8f551ca/src/App.cpp#L28-L32) for window management.

**AI involvement.** Codex appears in two consecutive NoGraphicsAPI commits that took opposite approaches. In tvox only the branch name codex/nographicsapi suggests possible involvement. Neither record establishes that an agent chose the library.

### Local inference · DwarfStar and Ollama

**DwarfStar uses GPU code from llama.cpp without building the entire library.** The engine imported [CUDA matrix multiplication kernels](https://github.com/antirez/ds4/blob/dd23541a2df726dae82fbba1cbb4fb233a6e5f02/cuda/mmq/VENDOR.md) from Entrpi/ds4, a fork that already used code from llama.cpp. Eight of 13 files examined matched the [2026-05-14 revision of llama.cpp](https://github.com/ggml-org/llama.cpp/commit/5c0e9468378eba6bf3cc1989ff5d62fbbe4d9e3a) byte for byte. Ollama [returned to running GGUF models through llama-server](https://github.com/ollama/ollama/pull/16031) to pick up new capabilities with llama.cpp updates.

**AI involvement.** Claude is a credited co-author of the [kernel import into DwarfStar](https://github.com/antirez/ds4/commit/0f62c620e8e60e2c9d3562cbce21ecd8eb1bbace). The kernels already existed. The record does not identify who proposed copying them or whether AI contributed to Ollama's decision to return to the server.

### Browsers · FastRender, SWB and Ladybird

**A browser can prohibit a layout library and still reuse layout code from another project.** FastRender [instructs agents to preserve its Taffy modifications](https://github.com/wilsonzlin/fastrender/blob/60c5d527f6f38d353fa893b73d6635bc9637c2eb/AGENTS.md#L14-L15). SWB [rules out Taffy](https://github.com/senko/swb/blob/07126da0a562bb5a753913ed7d87fb34e4bdae42/docs/adr/0003-dependency-policy.md#L20-L55). For CSS Grid track sizing, SWB developers [adapted part of Chromium](https://github.com/senko/swb/blob/605402dc68366d3695fd9d5d7c819740b6e5a0e5/crates/layout/src/grid/sizing.rs#L19-L23).

**AI involvement.** In SWB the [author delegated coding to an agent](https://blog.senko.net/ai-is-building-me-a-web-browser). That leaves open who set the rule against Taffy. In Ladybird, [Andreas Kling led the port of part of the LibJS JavaScript engine to Rust](https://ladybird.org/posts/adopting-rust/). He worked with Claude Code and Codex and required byte-for-byte agreement. The role of agents in a separate decision, [Ladybird's return from libxml2 to its own XML parser](https://github.com/LadybirdBrowser/ladybird/pull/14818), is unknown.

### Game physics · Concerto

**A web build constraint left the team maintaining two physics engines, one per build.** After [switching from Rapier to Jolt](https://github.com/GuilhermeGSousa/concerto/pull/39), the web build lost its physics simulation. The C++ toolchain used for WebAssembly [lacked threading primitives required by Jolt](https://github.com/GuilhermeGSousa/concerto/blob/bdddb95a590d43e9455f64934155a5aaa956fc97/plans/physics-rapier-wasm.md#L9-L48). The team [restored Rapier for the browser](https://github.com/GuilhermeGSousa/concerto/pull/47) and [kept Jolt for native builds](https://github.com/GuilhermeGSousa/concerto/blob/f697eff4a826bd2185f0c0c28e1c5560b5a57a55/crates/physics/src/lib.rs#L53-L68).

**AI involvement.** Claude is credited as a co-author of both changes and as the author of the [commit containing the return plan](https://github.com/GuilhermeGSousa/concerto/commit/bdddb95a590d43e9455f64934155a5aaa956fc97). The plan considers alternatives, but its starting point is already a request to bring Rapier back for the web. Who proposed that goal remains unknown.

### Data parsing · simdjson and ClickHouse

**One library reached ClickHouse 26.12 by two routes.** For number parsing, ClickHouse [directly calls](https://github.com/ClickHouse/ClickHouse/blob/v26.12.3.7-stable/src/IO/readFloatText.cpp#L285) fast_float [8.3.2](https://github.com/ClickHouse/fast_float/blob/236eba4d6b11852e16bd5b0166a0319d65496e0a/include/fast_float/float_common.h#L19-L21). The JSON parser simdjson [calls](https://github.com/ClickHouse/simdjson/blob/be21d521a67a3265e856253d0b2616c3dca6202d/src/from_chars.cpp#L62) its own embedded [copy of fast_float 8.2.10](https://github.com/ClickHouse/simdjson/blob/be21d521a67a3265e856253d0b2616c3dca6202d/include/simdjson/internal/fast_float.h#L1-L20). Updating the direct dependency leaves the second copy in place.

**AI involvement.** In the [simdjson discussion](https://github.com/simdjson/simdjson/pull/2825), Daniel Lemire described the task for Claude Code. Numbers had to be parsed directly into a 32-bit float to avoid double rounding. Lemire reviewed the code and requested removal of implicit type conversions. He did not specify who proposed embedding fast_float.

## 06 · Evidence and limitations

The core collection contains **80 cases from 57 repositories**. Of these, 79 fit the original sampling plan. Adding bat to 19 planned observations of library users brought that group to 20. The other two groups cover 40 feature requests and 20 deliberately selected replacements and reversals.

### 40 feature requests

The review traced how developers implemented a requested data or file operation and whether the request left room to choose the technology. Within 90 days of opening, 12 requests had related changes accepted. For two more, changes covered only part of the scenario. Acceptance alone does not guarantee that a feature shipped.

Two further requests had changes accepted later. Outcomes remained unknown for 18. Of the remaining six, two were duplicates, three had existing solutions and one was declined.

### 20 observations after maintenance announcements

What happened when projects learned that a dependency was losing support? The comparison followed code for a specific operation before the announcement and 90 days later. In two historical PCRE cases the reference date was the last release of the original series.

All nine projects using glog retained it on the paths examined. Of seven planned bincode cases, two switched packages, one used both options and four retained the previous path. In the additional case, bat still loaded assets with bincode. [Servo](https://github.com/servo/servo/blob/v0.1.0/components/script/dom/indexeddb/idbobjectstore.rs) changed IndexedDB serialization even though both names remained in its [package list](https://github.com/servo/servo/blob/v0.3.0/Cargo.lock). AI's role in these transitions is unknown.

Another project, sass-loader, retained optional support for Node Sass. The code examined in nginx and HAProxy still used PCRE. These two historical examples provide context only.

### 20 deliberately selected replacements and reversals

Seven of these cases came from searches requiring the phrase “Claude Code” in the pull request title or body. Searches for seven others admitted only merged changes. In total, 19 merges were confirmed, including one into a development branch.

Selection of feature requests was based on the task description regardless of AI mentions. Evidence mentioning AI appeared in 15 of the 20 replacements and reversals and in two of the 40 feature requests. In [ClickHouse](https://github.com/ClickHouse/ClickHouse/pull/121431), the pull request credited Claude Code. In [uv](https://github.com/astral-sh/uv/pull/22203), the later addition of astral-html brought in a package that credited Codex internally.

Search conditions influence how often AI is visible. These counts cannot establish whether developers use AI more often for library replacements than for new features.

### Limits of interpretation

**OpenAI Codex (Astra 6.3) annotated all 80 cases.** Its judgments covered who proposed the solution, what role AI played and whether the implementer could choose the technology. Claude Code (Opus 5.5) provided second opinions on selected cases. There was no second full annotation of the collection.

Could the same kinds of requests be compared across summer and autumn 2026? In a preparatory check, Codex formed 25 candidate pairs from 18 distinct requests. ClickHouse accounted for 13 of those requests and 22 of the 25 pairs. Each of its two summer requests was paired with the same 11 autumn requests. Godot contributed two pairs and Fluent Bit one.

Across all three projects, at most four pairs could be formed without reusing a request. The count of 25 measures how many combinations the agents checked. In the main collection, ClickHouse accounted for 7 of 80 case histories.

Codex prepared the anonymized descriptions for Claude and knew the mapping to the original requests. The agents assessed all 25 pairs separately. Both concluded that the two requests in every pair required different operations.

**Could the implementer choose the technology?** Each agent assessed that question for each of the 18 requests.

| Codex (Astra 6.3) | Claude (Opus 5.5) | Requests |
|---|---|---:|
| Insufficient evidence | No | 12 |
| Insufficient evidence | Yes | 3 |
| No | Yes | 2 |
| Insufficient evidence | Insufficient evidence | 1 |

In 15 cases Codex found the evidence insufficient and Claude gave a definite answer. In two cases the answers were directly opposed. The agents agreed only once, when both found the evidence insufficient. They interpreted the distinction between technical feasibility and authority to change a component differently. This exercise cannot establish annotation accuracy for the main 80 cases.

No suitable pairs remained for comparing summer and autumn decisions. There was also no comparable sample of new projects before and after the spread of coding agents. The evidence cannot establish changes in how often teams choose custom code or external libraries, or how often projects launch successfully. Silence about AI leaves its role unknown.

As of 2026-12-23, a supplementary log of new technical decisions contained no qualifying entry. Its observation window was still open until 2027-01-21 01:35:25 UTC. An empty log cannot establish how common the motive was.

The core series and thematic studies cover events before 2026-12-22 00:00 UTC. The DeepFist and uzi search also includes 2026-12-22. The 20 architectural proposals, Bun review, seven domains and 14 episodes concerning agent oversight address different questions and partially overlap. Their counts were kept separate. Method trials and local experiments were excluded from the findings. The study makes no estimates of labor or token consumption.

## 07 · Conclusion

The division of work varied even among projects moving to Rust. At Ladybird, Andreas Kling chose which parts of the JavaScript engine to port, set the order and required byte-for-byte agreement with the original. At GitHub, Stephen Toub set the migration strategy while an agent divided up work on one component and integrated the results.

**To understand what happened to a dependency, follow one function through to a release.** Who chose the implementation, whose code runs and who will fix it when requirements change? Bun took over maintenance of its memory allocator. ClickHouse kept its simdjson fork as the reasons for maintaining it changed. AetherSDR added DeepFist as an optional decoder. These cases cannot establish an industry-wide shift toward fewer libraries.

## Related research

Six studies and one engineering account from the initial literature review address questions close to those in this report. They help distinguish evidence from code, participants' estimates and decision histories. These publications are separate from the 80 cases.

### When custom code replaces a library

**Imports and new dependencies.** [Twist and Zhang, 2026](https://arxiv.org/html/2512.11589v2) examined 26,760 agent-authored pull requests. They found library imports in 29.5% and new dependencies in 1.3%. An import can use a package already in the project. For example, when moving away from Qt, OpenMS handed JSON processing to its existing nlohmann dependency. Detecting that switch requires tracking which library performs the operation.

**Replacing a subset of functionality.** [Singla and Davis, 2026](https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.64/LIPIcs.ESEM.2026.64.pdf) asked an agent to reproduce just the functionality each project used. Of 180 project–dependency pairs in their experiment, 166 replacements passed all checks in that experiment. In SensESP the team actually retained only the color operations it needed. Passing checks demonstrates feasibility. Establishing how often teams choose this approach requires evidence of decisions.

**Finding dependencies.** [Tang et al., 2022](https://arxiv.org/pdf/2209.02575) studied around 24,000 C and C++ repositories. More than 70% of the dependencies they identified were visible in build scripts. The Bun analysis follows the next step. After mimalloc disappeared from the build list, the mi_malloc call remained and the Bun team took over maintenance of the implementation.

### Migrations and their costs

**Why teams switch.** [He et al., 2021](https://2021.esec-fse.org/details/fse-2021-papers/40/A-Large-Scale-Empirical-Study-on-Java-Library-Migrations-Prevalence-Trends-and-Rat) studied the history of 19,652 Java projects. Commit messages, issues and pull requests revealed 14 common reasons for migrating, including maintenance and integration problems. In Concerto a web build constraint explains the return to Rapier in the browser. Claude's participation in both transitions does little by itself to explain the choice.

**What happens when maintenance ends.** [Miller et al., 2025](https://courtney-e-miller.github.io/papers/QuantifyingOSSDependencyAbandonmentResponse.pdf) found that users of widely used npm packages removed dependencies faster when maintainers explicitly announced end of life. Many projects continued using them. After 90 days all nine glog users examined here still used the library on the paths checked. There is no comparable group without an announcement to estimate the effect of the announcement itself.

**Estimated time savings.** In a [Google engineering account, 2024](https://www.research.google/blog/accelerating-code-migrations-with-ai/), Stoyan Nikolov and Siddharth Taneja describe moving Google Ads identifiers from 32 to 64 bits. The engineers involved estimated that AI cut the time roughly in half. This concerned a change of data type. The OpenMS record shows which parts stopped using Qt, but offers no comparable estimate for replacing a library, verifying the change and maintaining the result.

### Does an expected future switch affect the initial decision?

**How developers select libraries.** [Larios-Vargas et al., 2020](https://arxiv.org/abs/2005.12574) interviewed 16 developers from 11 companies and surveyed 115 developers. They identified 26 factors, including technical and economic considerations. This report examines one specific motive, the expectation that AI will simplify a later switch. The Bazel proposal anticipated a possible change of engine. The discussion revealed no link to expectations about AI. Planning for a switch alone cannot establish that motive.

## Appendices

[Four files compared across Lyra-SDR and AetherSDR](data/port.csv) · [DeepFist, uzi and related versions](data/versions.csv) · [20 earlier contributions](evidence/prior-contributions.csv) · [25 requirement pairs](data/pairs.csv) · [Report source index](data/references.csv)

[Data dictionary](data/README.md) · [Verification](METHODS.md) · [Agreement between agents](evidence/agreement.csv)
