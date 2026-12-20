# Scientific Plots Guru

[Latest release](https://github.com/volpatto/scientific-plots-guru-skill/releases/latest) · [Contributing](CONTRIBUTING.md) · [Skill](skills/scientific-plots-guru/SKILL.md) · [Sources](skills/scientific-plots-guru/references/sources.md) · [MIT license](LICENSE)

Ask your assistant to design a research figure, plot data in your existing codebase, review a chart against its source, or plan a graphical abstract. The skill tells the assistant how to check the scientific comparison and how to report what it could verify. Rendering requires a host with suitable tools. The skill itself consists of text files.

## Install

Download the **latest stable release** for your client. Each link downloads a file directly. Choose an [earlier version](https://github.com/volpatto/scientific-plots-guru-skill/releases) if you need to reproduce a specific setup. [SHA-256 checksums](https://github.com/volpatto/scientific-plots-guru-skill/releases/latest/download/SHA256SUMS) are available for all five downloads.

### ChatGPT, Claude or Gemini in the browser

Upload the ZIP for your product **without extracting it**. Each app expects a different folder layout.

| Product | Download | Import and use |
| --- | --- | --- |
| [ChatGPT](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) | [Download ChatGPT plugin ZIP](https://github.com/volpatto/scientific-plots-guru-skill/releases/latest/download/scientific-plots-guru-chatgpt.zip) | In ChatGPT web, open **Plugins → Add ZIP file** if available. Import the personal copy and enable it. Type `@` to select the skill or ask for it by name. |
| [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | [Download Claude skill ZIP](https://github.com/volpatto/scientific-plots-guru-skill/releases/latest/download/scientific-plots-guru-claude.zip) | Enable code execution and file creation where required. Choose **Plugins → Add → Upload plugin**. In the older interface use **Customize → Skills → + → Create skill → Upload a skill**. Enable the skill. |
| [Gemini Apps](https://support.google.com/gemini/answer/17094296?hl=en) | [Download Gemini skill ZIP](https://github.com/volpatto/scientific-plots-guru-skill/releases/latest/download/scientific-plots-guru-gemini.zip) | On a computer, choose **Customize → Skills → Create → Upload**, select the ZIP, review and create the skill. Ask for it by name. |

Availability varies by plan, product and administrator. The ChatGPT ZIP uses a [portable plugin manifest](https://developers.openai.com/plugins/build/plugins). The [standalone skill uploader](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) is a separate interface. Claude's ZIP contains a single skill directory. Gemini's ZIP opens directly at `SKILL.md`.

**No upload menu for skills?** If attachments are allowed, [download the Markdown guide](https://github.com/volpatto/scientific-plots-guru-skill/releases/latest/download/scientific-plots-guru.md), attach it to a conversation and ask “Use the attached Scientific Plots Guru guide to review my figure.” This supplies context for that chat only. Check confidentiality before sharing research material.

### Codex, Claude Code, Antigravity and Gemini CLI

1. **[Download the local installer ZIP](https://github.com/volpatto/scientific-plots-guru-skill/releases/latest/download/scientific-plots-guru-local.zip)** and extract it into a new folder. No Git checkout is required.
2. Open a terminal in the folder containing `install.py` and `skills/`.
3. Run the command below for your client. The installer needs Python 3.9+ and uses only the standard library. On Windows, replace `python3` with `py -3`.

| Client | User installation | Verify in the client |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `python3 install.py codex` | Open a new session. Use `/skills` or `$scientific-plots-guru` in the CLI. |
| [Claude Code](https://code.claude.com/docs/en/skills) | `python3 install.py claude` | Enter `/scientific-plots-guru` followed by your task. |
| [Antigravity](https://antigravity.google/docs/skills/) | `python3 install.py antigravity` | Reopen the workspace. Try `/scientific-plots-guru` or ask for it by name. |
| [Legacy Gemini CLI](https://geminicli.com/docs/cli/skills/) | `python3 install.py gemini` | Run `/skills reload` and `/skills list`. Google is [moving to Antigravity](https://geminicli.com/). |

To install for all local clients in one step, run `python3 install.py all`. You can also combine names. Local installation copies the skill and a checksum receipt. It does not install clients, use the network or sync with web accounts. Avoid duplicate copies in the same search path.

```sh
python3 install.py codex claude --dry-run
python3 install.py codex claude
python3 install.py codex claude --check
```

For a **single project**, add `--project /path/to/existing/project` to any command, including update or removal. To upgrade, extract the latest local installer into a fresh folder and run the same command there with `--update`. Use `--uninstall` to remove clean managed copies. A shared directory serves all clients that read it. Uninstalling one shared copy affects those clients.

<details>
<summary>Verify a download or update a web installation</summary>

Download `SHA256SUMS` from the same release. For example, to check the local ZIP, run `shasum -a 256 scientific-plots-guru-local.zip` on macOS, `sha256sum scientific-plots-guru-local.zip` on Linux or `Get-FileHash .\scientific-plots-guru-local.zip -Algorithm SHA256` in PowerShell. Compare the full digest with the line for that file. If it differs, discard the download and check the version before retrying.

For a web update, download the new ZIP for your app and use its update or import menu. Preserve any personal edits first. Check that only one copy is active.

</details>

<details>
<summary>Manual installation, paths and troubleshooting</summary>

Copy the entire [scientific-plots-guru folder](skills/scientific-plots-guru) into the appropriate parent. Check that `scientific-plots-guru/SKILL.md` and the adjacent `references/` directory are present. Keep your own backup when managing a copy manually.

| Clients | User parent | Project parent |
| --- | --- | --- |
| Codex and legacy Gemini CLI | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Antigravity App, CLI and IDE | `~/.gemini/config/skills/` | `.agents/skills/` |

Google documents the shared locations in its [migration guide](https://antigravity.google/docs/cli/gcli-migration/). A remote session needs its own accessible copy. If the skill is missing, reload the client, check the active account, workspace trust and skill permissions, then look for a duplicate folder level. A successful `--check` verifies files only.

The installer refuses to overwrite manual copies, linked destinations or files that differ from the neighboring `.scientific-plots-guru.sha256` receipt. If it stops, inspect the reported path and back up your changes. To switch to a fresh managed copy, move the old folder and its receipt, if present, outside the skills directory before installing again.

</details>

## Try it

> Use Scientific Plots Guru to plot the change in pressure drop for each filter. Match readings by filter ID. Explain the exception, give a caption and supply the code.

![In a synthetic example, pressure drop fell by 1–10 kPa in seven filters after cleaning. In F04 it rose from 21 to 24 kPa.](examples/paired.png)

In this [reproducible example](examples/README.md), the median within-filter change was −4.5 kPa. Subtracting the before median from the after median gives −4.0 kPa. Showing each pair also reveals the one increase.

### More examples

- “Review these two velocity fields. Check the color scales, vector lengths, masks and units. List only issues that could change the interpretation.”
- “Turn this notebook plot into a journal figure and a slide. Preserve the source values, explain the intervals and report the export dimensions.”
- “Plan a graphical abstract from these results. Show the comparison, identify the source of each number and check the result at thumbnail size.”

## What the skill reads

The [entry point](skills/scientific-plots-guru/SKILL.md) directs the assistant to the relevant guides.

| Need | Guide |
| --- | --- |
| Choose a display by task, sample structure or data density | [Plot selection](skills/scientific-plots-guru/references/plot-selection.md) |
| Interpret intervals, pairing, fits, prediction errors or calibration | [Uncertainty and models](skills/scientific-plots-guru/references/uncertainty.md) |
| Compare fields, phases, spectra, refinement studies or performance | [Computational and spatial figures](skills/scientific-plots-guru/references/computational.md) |
| Check accessibility, captions, layout, resolution and exports | [Design and delivery](skills/scientific-plots-guru/references/delivery.md) |
| Plan a visual summary and check thumbnail legibility | [Graphical abstracts](skills/scientific-plots-guru/references/graphical-abstracts.md) |
| Trace recommendations to the papers and design guides | [Sources and scope](skills/scientific-plots-guru/references/sources.md) |

## Generative AI disclosure

OpenAI Codex (GPT-6) generated this skill at the maintainer's request. It synthesized the cited literature and policies, drafted the instructions and documentation, created the synthetic example, and wrote and tested the installation and packaging tools. Human maintainers remain responsible for source verification, scientific accuracy, code review and release decisions. Automated checks do not establish human approval.

The local discovery test used Codex CLI 0.179.0-alpha.5.1 on macOS with isolated user and project profiles. All three web packages passed local checks. We also verified that ChatGPT connected the plugin and Gemini installed the skill. We did not test the Claude upload or figure generation in the web clients.

## Guidance for researchers in Brazil

The disclosure above describes how the skill was developed. Researchers are responsible for checking the requirements that apply to their own work, including institutional, funding and publication rules. The installed skill focuses on scientific figures. This section is for readers of the repository and is excluded from the installation packages.

- [CAPES Portaria 494/2026](https://www.gov.br/capes/pt-br/centrais-de-conteudo/documentos/portaria-ia-capes.pdf/@@display-file/file) addresses the use of AI systems in graduate work and limits certain uses in technical and financial reports. See articles 11, 14 and 33 for the different contexts.
- [CNPq’s research integrity guidelines](https://www.gov.br/cnpq/pt-br/composicao/comissao-de-integridade/diretrizes) address identifying generative tools and their purposes in research texts and electronic presentations. The [official register of CNPq ordinances](https://www.gov.br/cnpq/pt-br/acesso-a-informacao/institucional/atos-normativos/copy_of_2025/copy_of_portarias) lists Portaria 2.664/2026 on research integrity and Portaria 3.004/2026 on generative and predictive AI in CNPq-supported research.

## Maintenance and license

Read [CONTRIBUTING.md](CONTRIBUTING.md) for the development workflow, local testing, versioning and automated releases. See the [changelog](CHANGELOG.md) for changes by version and [behavioral checks](tests/scenarios.md) for tasks to try in a host. To rebuild and test a checkout, run the following commands in its root directory.

```sh
python3 build.py
python3 -m unittest discover -s tests -v
```

[MIT](LICENSE) covers the original repository materials. The cited papers, images and third-party materials retain their own terms. No publisher PDFs are redistributed.
