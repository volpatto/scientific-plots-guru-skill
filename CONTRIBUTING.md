# Contributing to Scientific Plots Guru

The [project repository](https://github.com/volpatto/scientific-plots-guru-skill) contains one skill and several ways to distribute it. For a change to the guidance, start with a short user request, the problem with the current response and the result you expect.

## Develop a change

Use Git and Python 3.9 or later. Building packages, installing the skill and running the tests require only the Python standard library. The commands below use a POSIX shell from the repository root. On Windows, use `py -3` for Python.

Clone the repository or your fork and create a branch from an up-to-date `main`. For a direct checkout, run these commands.

```sh
git clone https://github.com/volpatto/scientific-plots-guru-skill.git
cd scientific-plots-guru-skill
git switch -c improve-figure-guidance
```

| Change | Where to work |
| --- | --- |
| When the assistant should use the skill and how it selects a guide | [SKILL.md](skills/scientific-plots-guru/SKILL.md) |
| Detailed guidance, examples and evidence | [Reference guides](skills/scientific-plots-guru/references) and [source map](skills/scientific-plots-guru/references/sources.md) |
| Client metadata | [Codex interface](skills/scientific-plots-guru/agents/openai.yaml) and [plugin manifest](plugin.json) |
| Local installation, updates or removal | [install.py](install.py) and [installer tests](tests/test_install.py) |
| ZIP layouts and the standalone Markdown guide | [build.py](build.py) and [package tests](tests/test_packages.py) |
| Release notes, checksums and validation | [release.py](release.py), [release tests](tests/test_release.py) and [GitHub Actions](.github/workflows/release.yml) |

Keep the entry point short. Link every new reference from `SKILL.md` with a relative path and add its filename stem to `FIGURE_GUIDES` in `tests/test_packages.py`. Use the repository URL for `metadata.homepage` and `metadata.repository` in the skill. The plugin uses `homepage`, `repository` and `extensions.com.openai.interface.websiteURL` for the same address. Keep this URL in metadata only. The standalone guide inherits the skill’s YAML header. Edit the source files and regenerate [packages](packages). Hand edits to generated files will disappear on the next build.

Open each source you cite and check the relevant section or figure. State when a recommendation applies and identify any assumptions behind your interpretation. Keep the installed material focused on visual design, data fidelity and figure review. Keep guidance for researchers about their own responsibilities in the root README. Use synthetic examples or data cleared for redistribution. Keep confidential data and publisher PDFs out of the repository.

## Build and test

```sh
python3 build.py
python3 -m unittest discover -s tests -v
git diff --check
git status --short
```

The build writes four ZIPs (ChatGPT, Claude, Gemini and the local installer) and one Markdown guide. The tests compare the generated files with the source, check archive contents and local links, and exercise installation in temporary directories.

To try the installer without changing your user profile, keep `--project` on every command. You can open the temporary folder in a supported client before the last step.

```sh
project=$(mktemp -d)
python3 install.py codex --project "$project" --dry-run
python3 install.py codex --project "$project"
python3 install.py codex --project "$project" --check
python3 install.py codex --project "$project" --uninstall
```

For a behavior change, add a case to [the scenarios](tests/scenarios.md). Try the request in a fresh session and record the client, the version and the observed result. A passing file check cannot establish that an assistant interpreted the data correctly. If you change the [worked example](examples/README.md), follow its separate Matplotlib setup, rerun the script and check the rendered figure against the values and caption.

## Submit a pull request

Commit the source, tests and affected generated files together. Review the staged paths with `git diff --cached --stat`. Push your branch to your fork or the project and open a pull request against `main`. Include the motivating request, what changed, the evidence, commands run and any untested clients. Keep the [project disclosure](README.md) accurate.

Leave version changes and tags to the release maintainer unless the pull request prepares a release.

## Publish a stable version

### 1. Prepare the release pull request

Choose a patch for compatible fixes, a minor version for compatible additions or a major version for breaking changes. Use three integers without a suffix. The example below assumes the next patch is `1.1.1`.

1. Set `version` in `plugin.json` and `metadata.version` in `SKILL.md` to `"1.1.1"`. Only the tag and changelog heading use the leading `v`.
2. Add `## v1.1.1` above the previous release in [CHANGELOG.md](CHANGELOG.md). Describe user-visible changes and any migration steps.
3. Rebuild and run the tests above. Preview the release locally without uploading anything.

```sh
python3 release.py v1.1.1
(cd dist/assets && shasum -a 256 -c SHA256SUMS)
```

Use a fresh output directory. If `dist/` exists, pass `--out dist/preview-1.1.1` with an unused name and adjust the verification path. On Linux, `sha256sum -c SHA256SUMS` also works. Review `dist/NOTES.md` and the five downloads plus `SHA256SUMS` in `dist/assets/`. Commit the version changes, changelog and regenerated files in `packages/`. Leave the preview out of Git.

### 2. Tag the merged commit

Wait for the checks to pass and the release pull request to merge. Confirm that `origin` points to `volpatto/scientific-plots-guru-skill`, the working tree is clean, and the commit matches the reviewed release.

```sh
git remote get-url origin
git switch main
git fetch origin --tags
git merge --ff-only origin/main
git status --short --branch
git log -1 --oneline
```

**Pushing the tag publishes the release.** Replace the example tag with the version you prepared. Push only that tag.

```sh
tag=v1.1.1
git tag -a "$tag" origin/main -m "Scientific Plots Guru $tag" &&
git push origin "refs/tags/$tag"
```

The [workflow](.github/workflows/release.yml) checks pull requests and pushes to `main`. On a valid version tag, GitHub Actions rebuilds the downloads and publishes the release with the repository token. No personal access token is needed for the workflow.

### 3. Verify and recover

Watch [Actions](https://github.com/volpatto/scientific-plots-guru-skill/actions) and inspect the [latest release](https://github.com/volpatto/scientific-plots-guru-skill/releases/latest). Check its tag and notes. Download all five files and the checksum list from the [README](README.md) into an empty folder. Run the checksum command there. Keep asset names stable because the direct links use `releases/latest/download/` followed by the filename.

For a transient failure, inspect the logs and rerun the failed job. If an incomplete draft remains, confirm its tag and contents, discard only that draft, retain the tag and rerun the job. If the tagged source needs a correction, prepare a new patch release. Never move a published tag or replace its files.
