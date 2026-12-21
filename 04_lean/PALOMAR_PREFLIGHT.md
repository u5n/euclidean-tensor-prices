# Palomar preflight for PriceBarrier

**Local packaging check, December 22, 2026 (UTC+8).** The selected project contains the substantive Lean development. The current comparison covers 27 supporting theorems. This document records the checks before public submission. Consult the verification workflow for subsequent runs. It makes no registry or human review claim.

## Project selection

The repository root contains both manuscripts and the selected Lean project. The [policy on project selection](https://github.com/PalomarRegistry/PalomarPolicy/blob/main/CONTRIBUTING.md#61-a-lean-project-below-the-repository-root) expects slash-separated intake paths relative to that root.

| Form field | Value |
|---|---|
| Selected project | `04_lean` |
| Comparator path, explicitly required | `04_lean/comparator.json` |
| Metadata path | `04_lean/formalization.yaml` |
| License detected at repository root | `LICENSE` with SPDX identifier `MIT` |
| Modules | `Challenge` and `Solution` |
| Repository and commit | `u5n/euclidean-tensor-prices` at the full revision checked by the [verification workflow](https://github.com/u5n/euclidean-tensor-prices/actions/workflows/palomar.yml). |

The additional [local license](LICENSE) and [citation file](CITATION.cff) travel with the Lean directory. Only one conventional license file is present at the repository root. Mathematical-source paths beginning with `../` in [formalization.yaml](formalization.yaml) are bibliographic locations relative to that file. The paths supplied to the intake form are the repository-relative values above. Keep the manuscripts in the repository so a reviewer can read them at the same commit.

## Policy and local results

The [contribution policy](https://github.com/PalomarRegistry/PalomarPolicy/blob/main/CONTRIBUTING.md) reviewed for this package had Git blob `c58dc7b0ab8e8f8fb10644efae07f3df9c354c79`. The identifiers below record file blobs only.

| Policy item | Local finding |
|---|---|
| Sections 2.1 and 2.2 | All three Lean files use the module system. Challenge has 910 physical lines and 39,252 bytes. Solution has 965 lines and 40,884 bytes. The local comparison driver has 28 lines. All are within the repository-wide 10,000-line limit per Lean source. |
| Challenge advisory | **Expect a warning.** The Challenge exceeds both 300 lines and 32 KiB. It stays below the hard limits of 1,000 lines and 100 KiB. The 8 MiB limit for each rendered Challenge page file is a separate server-side check. |
| Sections 2.2 and 2.3 | Deliberate holes in Challenge are permitted. The rules do not require them. Both modules retain complete proofs. Neither target module contains a placeholder, custom axiom or proof by native evaluation. The names, axiom list and target count are recorded in [comparator.json](comparator.json). |
| Section 2.4 | Challenge and Solution each publicly import only Lean core `Init`. [CompareLocal.lean](CompareLocal.lean) imports Lake for the local comparison and is outside both target modules' import closures. The [Lake manifest](lake-manifest.json) was generated with Lake 4.36.0 in a temporary directory from the TOML file and toolchain. It has no package dependencies. |
| Sections 2.5 and 3 | The two MIT texts match. The responsible human and author are Haozun Huang. Both companion manuscripts are cited as sources for specific formalized steps. OpenAI problem 379 supplies background. The declared origin is source-based. Human review is recorded as unchecked. |
| Metadata validation | The [v0.4 schema](https://raw.githubusercontent.com/mathlib-initiative/formalization.yaml/main/schema/v0.4.schema.json) passed with SHA-256 `25ff6b25ca4511635aff4443cf20480c15e59dddf19591c730950b442ea54fce` for the schema file. Both CFF files passed the [CFF 1.2.0 schema](https://github.com/citation-file-format/citation-file-format/blob/main/schema.json). The [arXiv](https://github.com/PalomarRegistry/PalomarSubmission/blob/main/taxonomies/arxiv-categories.json) and [MSC](https://github.com/PalomarRegistry/PalomarSubmission/blob/main/taxonomies/msc2020-codes.json) snapshots contain the selected codes. |
| Toolchain eligibility | [Minimum](https://github.com/PalomarRegistry/PalomarSubmission/blob/main/toolchains.json) `v4.35.0-rc2`, blob `9022506963e460170c7f90c3547e85e0891753c0`. The pinned `leanprover/lean4:v4.36.0` meets it. |
| Section 8 rendering | **Best effort.** The [Verso window](https://github.com/PalomarRegistry/PalomarSubmission/blob/main/verso-toolchains.json), blob `a545243adfba423ce6290640de4a8cef015a21be`, lists `v4.37.0`, `v4.37.1` and `v4.38.0-rc2`. This is a rendering support window. If the actual render returns `toolchain.render_unsupported`, a compatible toolchain and fresh proof replays will be needed. |

## Preserved evidence

The [recorded run](run.log) used Lean 4.36.0 for Windows, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. It reports a build using warnings as errors, `Lake.Check.compareAt` for all 27 targets and kernel primitives, and `Lake.Check.checkAxioms` for both proof closures. The permitted axioms are `propext`, `Quot.sound` and `Classical.choice`. It lists the actual dependencies for every target.

The six solution checks recorded PASS for `leanchecker`, `leanchecker-paranoid`, `lean4lean`, `nanoda_bin`, `con-leche` and `con-ron`. The last two record how they treat generated syntax declarations and pinned natural-number operations. The two Lean checker modes are counted as separate invocations. These runs used local exports on Windows. Palomar performs its own isolated checks.

| Unchanged file | SHA-256 from the preceding verified bundle |
|---|---|
| [Challenge.lean](Challenge.lean) | `0f0f0f08e08ea2e47d49aed8fb0256315c560816038e87f0e8a55f5063aa231e` |
| [Solution.lean](Solution.lean) | `581be996723409ac88db3e30d674e58a4ddd1304fad6c8e0797f38f5e4a4f728` |
| [CompareLocal.lean](CompareLocal.lean) | `7a38b74fc19dd666bdfa0264c5013e7f59fa3e86da1554a1b2e35a4ae792de10` |
| [run.log](run.log) | `364f5b4b67e9a2825970e8e91fc540ad2a64250a6ad6cc3273c31450a14f4bc5` |

The release verifier checks these four baselines separately from the refreshed manifests. The earlier log has been preserved without replay or modification. For an optional new local comparison run `python -B check.py` in this directory with the indicated Lean distribution. The [declaration guide](README.md) identifies what each theorem proves, including restrictions on split weights, shell moments, comparators and recovery of row relations. Neither manuscript is fully formalized.
