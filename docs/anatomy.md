---
name: anatomy
desc: |
  The corpus law: repository layout, precise claims, free-form research,
  evidence, verification tiers, generated views, source records, and
  naming, followed by the Erdos-specific rules for problem pages, the
  library, project claims, and repository checks. Binding for every
  contribution to wiki/ and library/, regardless of the tools used.
tags: []
sources: []
created: 2026-09-05T01:22:27Z
updated: 2026-12-22T16:00:55Z
---

# anatomy

***

`wiki/` is the mathematics wiki, whose children include:

- `research/` holds approaches, attempts, useful partial results, and dead ends.
- `theory/` holds precisely stated claims, including open and refuted claims,
  with their proofs or refutations, evidence, and independent verification.

The library is a second wiki beside it: `library/` holds source digests and
individual literature results, and the two wikis link each other through the
wiki tool's external links (`[[../library/...]]` from `wiki/`, `[[../wiki/...]]`
from `library/`).

The distinction is purpose, not maturity: an open proposition belongs in theory;
an approach to proving it belongs in research, even if it concerns only that
claim. A source result has one canonical library page, linked wherever consumed.

`lean/` holds the kernel corpus. `tools/` holds shared Python APIs, maintained
commands, generators, and required checks; root `tests/` holds its test suite
and repository-wide checks, outside the mathematical corpus. `scripts/` holds
standalone maintenance programs run from the repository root. Root
`pyproject.toml` owns packaging and check configuration, and tracked `uv.lock`
pins the local `.venv/`. `docs/` holds repository conventions and method; none
of its rules requires AI agent tooling.

The corpus on `main` and public contribution branches is timeless: it states
what is known, why, and what remains unresolved. It carries no current
assignments, active budgets, run logs, checkpoints, or cleanup instructions
inherited from a previous run. Scratch and operational records belong in ignored
repository-root `tmp/` or private runtime storage, never in corpus citations.
Mathematical verification records and useful witnesses are durable evidence, not
operational logs. A fresh clone must support continuing the mathematics without
recovering someone's private runtime state.

Prose carries no as-of dates and no change logs. A page states what is known,
not when its author looked or how the page once read: it gives no date on which
the corpus read or checked a source that does not change, such as a printed
paper or a fixed arXiv version ("read on the page images on 2026-09-18"), no
date on a sentence that only records that a search was done, and qualifies no
statement by a date ("as of 2026-10-07"). When what is known changes, the page
is corrected in place: it never records what it used to say, when it changed or
who changed it, since git holds that history. A date stays only where it is a
fact in its own right: the date a review examined or accepted something; the
date a Lean clean check or carry-forward check ran; the date of a literature
search whose findings the page reports, found or not found, since the literature
changes ("no journal version was found in a search on 2026-09-17"); a snapshot
of an outside source that can change and that the page relies on, such as the
erdosproblems.com page as the Source line accessed it ("accessed 2026-09-04"), a
forum thread, a registry, a live page ("page last edited 2026-04-06") or a
repository ("its commit of 2026-09-15"), and the reading of a license page,
whether or not the release holds the file; and an outside event in the history
of a problem or a source, such as a publication, posting, submission, revision
or a problem catalog's decision, with the dates a claim page's name and a link's
`date` carry. A filed review whose subject has since changed may say so on the
owning page, without a date. When an as-of date is removed, an observation that
held only on that date ("the repository had no statement file on 2026-09-27") is
dropped or kept as a dated observation of the outside source, never restated in
the present tense as if it still holds.

Understand material before importing it: identify its statement, scope,
dependencies, and warranted standing, and run available executable checks.
Reorganization preserves useful mathematical content, evidence, and
obstructions; a substantive omission needs an explicit mathematical reason.
Removing duplication or run administration must not erase the only explanation,
witness, or warrant.

## Claims

A claim is a single, precisely stated mathematical proposition. Every claim gets
a folder under an area in `wiki/theory/`, at any depth: thematic organizing
subtrees are encouraged wherever related claims read as a unit. A **claim
directory** is exactly a directory named `L<id>_<slug>` whose `_index.md`
carries the matching `id:`. The ledger generator enforces the bijection and
rejects mismatches or duplicates. An **organizing directory** has a plain name,
no `id:`, and a description. Claims never nest inside claims. Reorganizing a
subtree updates its links in the same change.

```
wiki/theory/<area>/L<id>_<slug>/
├── _index.md          # required: metadata, statement, standing, roadmap
├── _proof.md          # proof, when one exists
├── _refutation.md     # refutation, when one exists
├── <freely named>.md  # supporting mathematical pages
└── evidence/
    ├── main.py        # verification entry point: exit 0 = green
    ├── util/          # claim-local Python helpers
    ├── assets/        # exact inputs: fixtures, witnesses, frozen data
    ├── verify/        # independent reports and runnable verification legs
    └── output/        # ignored, reproducible run output; never committed
```

`_index.md` frontmatter carries `id` (an immutable L-number), `statement` (exact
prose, with its conventions named), `status` (`open`, `proved`, or `refuted`),
`tier` (0, 1, or 2; absent while open), `lean` (the claim's own Lean
declaration, when its triple is landed; see Generated views), and `depends_on`
(claim IDs). Coordinate new IDs with a maintainer before allocating them;
concurrent work may use disjoint allocated blocks. An allocated ID never changes
or gets reused, even when its card is no longer in the tree. Neither allocation
nor verification requires a particular contributor role or messaging system.

The optional `standing` key takes exactly one sanctioned value, `stale`: a
refuted or no-longer-warranted premise has invalidated the claim's verification.
The row no longer warrants its prior verified standing, though qualified
provisional use remains available. A stale card may carry a fragment-survival
note, with retained mathematical evidence, showing that it consumes only
surviving fragments. That analysis is useful but does not lift the mark;
independent re-verification of the dependent whole does. The claim's body states
its significance, how to verify it, current standing, and roadmap. A refuted
statement remains precise, with its reason visible.

The optional `assumes` key takes exactly one sanctioned value, `compiler`: the
claim's own Lean proof uses `native_decide`, so the axiom audit admits compiler
axioms for it under [[compiler_trust]] after re-evaluating each one, lists them
in the claim's row of `lean/Manifest.json`, and the card says so. It requires
`lean` to name the claim's own `claim` or `refutation` declaration
(`Erdos.L<n>.claim` or `Erdos.L<n>.refutation`), sits directly before `lean`,
and is independent of `tier` and of `status`; status-to-role coherence stays the
reference linter's job. It is dropped in the change that lands a kernel-only
proof of the same declaration. The reference linter fails a card without the key
whose manifest row lists compiler axioms and whose claim surface includes a
`claim` or `refutation` declaration, and a card with the key whose row lists
none; the card's standing paragraph carries the compiler sentence under
[[compiler_trust]].

`depends_on` declares substantive consumption, no more and no less. A claim
declares an edge to another claim exactly when its statement or proof uses that
claim's result, or when its statement is written in terms of that claim's
statement or definitions: a conditional claim names the other's statement as a
hypothesis, and the standing prose says so. A claim whose statement concludes
another claim ("then L527 holds") declares no edge to it: the implication does
not use the claim it concludes, and an edge would make a proved implication
depend on an open claim. Its Roadmap names that claim instead, as the claim it
works towards. A Lean proof uses every result its proof closure reaches, one
reached only through another claim's Lean proof included. It declares none for
prose context, none for a Lean import alone, and none in the reverse direction,
where the cited claim carries out this claim's construction. The frontmatter
graph is therefore an index, not a complete census. When a claim is refuted, the
search for the claims it affects (its blast radius) runs over prose citations:
the statement and proof sites that cite it. Declared edges are an entry point
into that search, never its boundary. Lineage or context recorded in
`depends_on` is a defect for the same reason: it marks claims as exposed when
the cited sites do not warrant it. Record lineage with labeled links or a bare
ID in prose instead. Before treating any declared edge as exposed, a
blast-radius assessment audits the cited statement and proof sites.

Every claim's body carries a `## Roadmap` section describing its current
mathematical obligations and linking relevant research. Checkbox items may mark
held and open obligations; any suggested next steps explain what they would
establish. Detailed approaches live in research instead of being copied onto
claim cards. A closed claim with nothing open says so in one line.

Roadmaps are rewritten in place. They do not carry assignments, run dates,
costs, references to work sessions, or notes that work is ending. Unresolved
mathematical gaps and limitations on verification remain visible when work
stops; a change of plans does not discharge them. When a result discharges a
roadmap item or changes standing, reconcile the owning page in the same change:
check the item, rewrite the limitation, and state only the tier warranted by the
accepted record. A superseding note beside incorrect standing prose is not a
repair.

`_proof.md` and `_refutation.md` are reserved for claims — only propositions
have proofs and refutations. `_proof.md` holds the claim's proof as recorded —
on a refuted-as-stated row the original argument remains the artifact of record;
`_refutation.md` identifies what was refuted: the statement, or a supplied
argument. A counterexample or disproof defeats the statement; an invalid proof
alone leaves its truth unresolved. Preserve failed-premise analyses with that
distinction explicit. Proof and refutation records may coexist on one claim. The
canonical proof is a judgment call; alternates live as supporting pages.

## Research

Research pages are free-form. Their useful content is the idea, its mathematical
support, the obstruction or gap, and what would resolve it. They need no fixed
headings, mandatory roadmap, promotion ladder, or approval from agent tooling.
Review an idea for mathematical value and search existing material before adding
it; raw brainstorming transcripts and chronological work diaries stay in
scratch. If an idea is already ruled out, sharpen or extend the existing
obstruction instead of creating a duplicate page.

**Lead**, **route**, and **door** are optional descriptions: an observation, a
developed approach, or a way into a target. Existing folders with those names
may be kept for navigation. They are not required stages, and whether anyone is
assigned or paid to work on an approach never changes its mathematical category.
Existing `open`/`dead`, `open`/`walled`/`dormant`, and `complete` status words
can stay as compact descriptions; no research page needs that taxonomy.
Conditionality and convention sensitivity belong in the prose.

A dead end states its obstruction precisely enough to prevent rediscovery and,
where appropriate, the condition that would justify reopening. Distinguish a
proved obstruction, linked to its claim, from a tentative judgment. Reopening
explains how the condition is met; it does not silently weaken or erase the old
obstruction. Correcting a mistaken obstruction is an explicit, justified change.
When a claim closes, reconcile research that the result settles while retaining
independently useful ideas and refutations.

A reformulation states its implication direction: equivalent, stronger, or
weaker but informative. An unproved bridge remains an open obligation; a
rephrasing does not acquire the target's warrant. Explain whether the idea
weakens the problem sufficiently, imports a tool, or changes vocabulary. In the
last case, name the concrete computation, theorem, or reduction the new wording
enables. A missing ingredient can itself be useful research when the page says
what must exist, what it would establish, and how one might construct it.

Every sustained attack maintains an editable **proof sketch**, on its research
page or a linked page. Exploration may find routes before a sketch exists. The
sketch states the precise target and scope, proposed argument, dependencies and
gaps, and current mathematical standing. Explain how the argument would reach
the target, including how adjacent steps compose when their conventions or
hypotheses differ. Prose is the default; no fixed headings, graph format, or
Lean development is required. Contributors may improve or replace the
decomposition, and wholly new routes are welcome.

A sketch distinguishes **held links**, **provisional premises**, and **gaps**. A
held link cites its supporting argument or claim with its actual verification
standing and scope qualifications. Distinguish an author-recorded proof from an
assumption still lacking proof. A gap states the missing mathematics and links
relevant research or an open claim when available. Shared provisional premises
are normal: state them precisely in an accessible place and expose their use in
the dependent argument. Contributors and separate lines of work may build on
them without an audit or repeated per-use disclaimers.

A composition of author-recorded proofs remains author-recorded. An argument
using an unproved premise establishes at most an implication conditional on that
premise; verifying the implication does not establish its antecedent. A sketch
with unresolved gaps does not prove its unconditional target. State what the
route does establish and what remains unsupported. Update the sketch when a
premise changes, an argument fills a gap, or a supporting result is refuted or
becomes stale, preserving valid conditional results and useful obstructions.
Closing a gap, sharing a result, or drawing a complete sketch does not itself
change a claim's tier.

An argument using an inventory, witness, exceptional set, or computed data
provides its construction or a proof of existence and of every property it
consumes. Preserve exact data needed for computational checks. Merely naming an
object with desired properties leaves an obligation; a valid nonconstructive
proof does not require displaying every element. Precise results of independent
value receive claim pages in theory, linked from the research that uses them;
speculation itself carries no claim tier.

Topic-specific probes live with the research in `evidence/`, under the evidence
contract below. A probe checking an obstruction exits successfully when the
stated obstruction holds. Such probes are run when their mathematical content is
assessed; their presence does not make every exploration a global gate. Shared
or reusable maintenance helpers belong in `tools/`.

## Evidence

`main.py` is deterministic, states what it checks, exits nonzero on failure, and
documents expected runtime. Offer `--quick` when a full run is expensive; the
default run is the full check. Every asserted clause needs a proof or evidence
of explicitly stated scope. Each computational check must test the property it
claims and fail when its specified obligations fail. A clause outside that
coverage remains unsupported by the check; a finite computation proves a broader
claim only through a justified reduction. Preserve independent mathematical
arguments for noncomputational results; do not manufacture code to stand in for
a proof. Tautological checks warrant nothing.

Every file in `evidence/` has a defined home:

- `util/` contains Python helpers.
- `assets/` holds exact inputs read by the checker: fixtures, frozen data,
  witnesses, useful finite coverage, or partial constructions. Inputs are part
  of the mathematics and open to a verifier's scrutiny, even when generated by
  an earlier search. Preserve the actual data and its scope, not just a prose
  description or success summary. A committed input is identified by its path; a
  checker does not pin it by byte hash unless the pin is on the closed gold list
  under 'Gold pins' in the
  [[verification#erdos-specific|verification contract]]. The other values the
  identity binding convention admits are tool data, the listed expected digests
  of objects a program recomputes, and an external source's commit where a
  record relies on that exact content, as that contract lists them; a held paper
  or upstream archive carries no SHA-256 line on its source card, since the Git
  LFS pointer of every held PDF, and of each data asset that `.gitattributes`
  lists by exact path, records its size and SHA-256, and any other held file is
  identified by its path. Generated views keep whatever their tooling writes,
  and a verbatim copy keeps the digests it prints: a quotation of a source, an
  external URL, a transcription or retained copy of a third-party file, or a
  preserved snapshot of reviewed text. Any other 64-hex digest in the tree is a
  pin, legal only when the gold list names it and the page that holds it states
  its reason — a new pin is added to the list in the change that lands it.
- `output/` contains only disposable files generated by a run. It is ignored and
  never committed. Captured terminal output and cached success summaries carry
  no evidentiary weight.
- `verify/` holds independent assessments and runnable verification legs,
  governed by [[verification|the independent verification contract]]. It holds
  no review budgets, message transcripts, or process logs.

A claim's independent verification legs are alternative derivations or
constructions made by a fresh-context verifier. Computational legs follow the
same executable contract as `main.py`: deterministic, with failure reported by a
nonzero exit. Noncomputational legs retain the mathematical derivation and
attacks. These are frozen records, not continuously gated checks; the evidence
command (`erdos evidence`) runs only the legs enrolled as its entry points (a
`main.py`, or a program declared `# evidence: entry`) in its reports, which gate
nothing; [[tools]] "Evidence command contract" states which programs it starts
and which program regions it reports as coverage gaps. Re-run relevant
computational legs when assessing their content and for promotion,
re-verification, and removal of a stale mark.

Verification legs are **maintained, never re-derived**: mechanical maintenance
of paths, filenames, comments, or self-containment is legal and listed on the
record's index page; the substantive checks are not quietly changed. A changed
check is a new leg, or the old leg is explicitly retired. Preserve the exact
audited subject and its attribution. A leg names the paths it audited and the
date; it carries no commit and no hash list of the files it read, since a
history reset removes the commit and a hash list breaks under the mechanical
maintenance this paragraph permits. Every input the leg needs to rerun stays in
durable assets, or the leg is marked historical, naming the date of the text it
read. Never relabel a repaired statement as the subject of an earlier audit.
Wiki-generated `_index.md` cards are tool-owned and exempt from the
evidence-file layout rule.

Where two or more independent probes carry a claim, use per-probe subdirectories
under `evidence/`, each following this contract. The top-level `main.py`
aggregates every probe and fails if any fails. Keep the probes independent and
their required inputs available.

A gate that reads cached artifacts instead of rerunning the computation it
vouches for is defective. Re-execute the relevant generators and read their
outputs; exit 0 over stale summaries certifies nothing. A checker may validate a
retained mathematical witness instead of repeating its discovery search, but
must establish the property actually claimed from that witness. If several
drivers print the same named constant, rerun every affected driver when its
statement or calculation changes and reconcile contradictory outputs. A
successful exit code alone does not establish agreement.

## Tiers

Tier is the kind of scrutiny a claim has survived, warranted by this tree alone:

- **2:** the named Lean declaration exists here, passes the axiom audit
  (`propext`, `Classical.choice`, `Quot.sound`, and the compiler axioms
  `native_decide` mints, each re-evaluated by the audit and recorded on the card
  as `assumes: compiler`; no `sorry`, no custom axiom), and faithfully renders
  the claim's whole statement, confirmed by an independent whole-statement
  fidelity audit under [[verification|the verification contract]]: a
  fresh-context review graded by a separate fresh-context grader, each given
  only its assignment, with the clean-checkout Lean gate run by a non-author at
  promotion, its report of any compiler axioms cited in the acceptance. The
  grader asserts the tier; where a separate decision record applies the grader's
  accepted judgment, that record asserts it — its decider is a non-author
  distinct from author, reviewer and grader, it cites the grade and the clean
  gate, and whoever files it supplies no tier assertion. The warrant is bound to
  the Lean tree that the dated clean gate checked, keyed to the build inputs
  under `lean/`, and carries forward over later changes to them while the
  ordinary gate passes and the claim's statement is unchanged in meaning, the
  carry-forward rule of [[verification]] "Exact subjects and durable evidence";
  a change to the statement's meaning (its declaration, a definition it reaches,
  its manifest row over every field both rows carry except `module`, or the
  card's statement field) ends coverage of the new tree until the claim is
  re-graded. A later change to the build inputs does not by itself lower the
  card: the tier field keeps the tier the warrant established, the card names
  the dated gate, and a change that ends coverage is listed on the card, without
  its date, with what it touched until a grade or decision for the claim
  re-binds the warrant. A record's own validity condition governs: when a
  condition it states ("holds only while", "takes effect only when", "falls if",
  or a condition on a premise's tier) fails, its assertion is not in force and
  the card states what its other retained records warrant; only a grader can
  waive a grader's condition, except where the carry-forward rule governs a
  later change to the Lean build inputs, or a change touches only Markdown,
  license texts or attribution records under `lean/`, or only comments in a Lean
  file. A card keeps tier 2 only if its records meet the tier law as it stands,
  whenever it was promoted.
- **1:** the claim survived independent, fresh-context adversarial verification
  charged to refute it.
- **0:** the claim is recorded by its author.

Never assert a tier the tree cannot warrant. Never promote your own work. A Lean
declaration proving only a fragment is a **partial kernel warrant**: the claim
keeps its evidence-earned tier and its standing prose explicitly names the
covered scope. A populated `lean` field is not whole-statement coverage.

A locally rebuilt, kernel-replayed external formal proof whose whole statement a
graded fresh-context review found faithful counts as documented independent
acceptance of that external result. It confers no tier on a repository claim
unless the proof is landed in the accepted Lean closure under the tier law.

An external Lean proof may also be accepted, as a named exception, on a
published verification record in place of the local rebuild and kernel replay of
the preceding paragraph. Its statement still has the graded fresh-context
review. Its source card states the exception, each record it rests on and what
that record covers, and that this repository made no rebuild or replay of its
own. The exception covers exactly the theorems the card lists, not the source's
other declarations, and it confers no tier. The Lean proof of the Riemann
hypothesis and of the generalized Riemann hypothesis for Dirichlet $L$-functions
released on 20 November 2026 is accepted this way
([its card](../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index.md)).

A declaration of the Lean proof of the Riemann hypothesis and of the generalized
Riemann hypothesis for Dirichlet $L$-functions other than the five theorems is a
conditional premise wherever a page uses it: its statement is read and its proof
is not, until a check of its own accepts it. Such a check accepts one
declaration at a time, and only when the declaration proves useful for an Erdős
problem: its statement is read clause by clause against the Lean at the pinned
commit, the axioms its proof depends on are listed and checked against those
that this section admits, and the record of both, with its date, is filed under
the Lean proof's card's `evidence/verify/`. The acceptance covers that
declaration's statement alone, as the record states it, and confers no tier; a
result that uses an inner declaration not so accepted holds only on the
condition that the declaration does.

Independent review is commissioned only when pivotal mathematical uncertainty
plainly threatens substantial wasted downstream effort on a credible route to a
meaningful result. A promising route, candidate gap closure, or reuse makes a
statement eligible for review; none is an automatic trigger. Shared provisional
work keeps its explicit dependencies and inherited qualifications without
creating an audit requirement. Dedicated formalization follows independent
mathematical verification; Lean may be used earlier when it helps discovery. A
proof or disproof of the target problem must receive whole-conclusion
independent scrutiny before it is presented as an accepted solution, and a
solution resting on a compiler-assumed proof says so where it is presented and
owes the kernel-only pass under [[compiler_trust]]. Intermediate complete
arguments may be retained as author-recorded proofs without automatically
commissioning review. The [[verification|independent verification contract]]
distinguishes focused reviews for research decisions from whole-statement audits
that warrant a tier.

## Generated views

`wiki/lemmas.md` (the ledger) is generated from claim frontmatter: the sources
are hand-written and the views are generated, and the gate regenerates the views
and requires an empty diff. `wiki/standing.md` is a second generated view of the
same frontmatter: the compact standing table (readable claim name, area, status,
tier, Lean declaration), without the statements. The same `erdos ledger` run
regenerates it.

On the Lean side there is no hand-maintained roster. `lake exe audit` walks
every declaration in the corpus; its axiom check has no opt-out and cannot be
silenced. It checks the claim surface (`Erdos.L<id>.statement` / `.claim` /
`.refutation`), and `lake exe audit --emit` writes `lean/Manifest.json`, which
is committed and checked for freshness. Each claim row of the manifest records,
among other fields, `depends` and `compiler`. `depends` is the kernel dependency
check: the ids of the other claims whose namespace constants the proof closure
of the claim's triple reaches. The reference linter gates every recorded id
against the claim page's `depends_on`, so a page always discloses what its
kernel proof relies on. `compiler` lists the compiler axioms that
`native_decide` minted in the triple's closure, each with a declaration whose
proof term uses it and that declaration's module; the reference linter matches
them to the card's `assumes: compiler` in both directions.

A claim's `lean:` field names one of that claim's own triple declarations
(`Erdos.L<id>.statement`, `.claim` or `.refutation`). The field certifies the
claim's own statement/claim/refutation triple. It never points into another
claim's namespace or at a declaration outside every claim namespace. When a
card's statement is held in the kernel only by an interior theorem of another
claim, or only by a disclosed fragment landed outside its own namespace (a
vocabulary landing), the card leaves the field empty and names the holding
declarations in its standing prose. The ledger scan enforces this rule on every
pin, at every tier. The reference linter's forward check verifies the pin
against the manifest for tier-2 claims only. A pin on a claim below tier 2 that
names no surfaced declaration is therefore not covered by the forward check;
only a source grep checks that its declaration exists. The backward check gates
the pin of every claim that surfaces in the manifest, at any tier.

Generated files carry whatever their tooling writes, including the manifest's
statement fingerprints. They are never hand-edited and never cited by digest:
cite a generated view by name, and in a record, with the date it was read.

## Library cards

The library organizes sources in folders, with a source digest in `_index.md`
and individual lemma or theorem pages where useful. Preserve original result
labels in their filenames and headings. The source digest links its result
pages; a result has one canonical statement and proof discussion, linked from
its consumers rather than duplicated. A held source file — a downloaded paper or
an upstream archive — is described on its source card (`_index.md`) by what it
is, the URL it was fetched from, and the license or usage terms observed for it:
a `license` frontmatter term per held file, with the place and the date the term
was read stated in the card's text (`library/_index.md` gives the vocabulary).
The card carries no SHA-256 line: the Git LFS pointer of every held PDF, and of
each data asset that `.gitattributes` lists by exact path, records its size and
SHA-256, any other held file is identified by its path, and result pages and
consumers link the source card instead of repeating its provenance. A
bibliography entry or a held PDF does not imply that all of its results have
been extracted or verified.

Authored library pages are the corpus's own exposition of a source, never a copy
of it. A result page states the result in the corpus's own words, keeping the
source's hypotheses, quantifiers and parameter ranges, and gives a proof pointer
or a sketch written here; it does not transcribe the source's proof. A quotation
is short, marked as one, attributed to its page, and used only where the exact
wording matters: a definition, a conjecture as posed, a phrase whose reading is
disputed. Digests and Bears-on rows follow the same rule. The held PDF, and a
transcription kept beside it as a reading aid, are the only files that carry the
source's text.

Every short work the library holds under an open license has its full
transcription beside its PDF, the markdown file of the PDF's stem
(`author_year_slug.md` beside `author_year_slug.pdf`,
`author_year_slug_arxiv_v2.md` beside `author_year_slug_arxiv_v2.pdf`). Three
cases may go without one, and the card says which in a sentence and in its
`transcription` key: `book` for a whole book, `terms` for a work whose holding
terms forbid a full copy, and `unreadable` for a source the converter cannot
read. The key is a scalar for a card holding one PDF and, like `license`, maps
each untranscribed PDF's file name to its reason for a card holding several.
Where the holding policy admits only open licenses, a work not under an open
license has no transcription, since the library holds no file of it; where a
repository holds works under the terms their cards record, a transcription
shares its PDF's term. No full transcription of a work held under reserved terms
is typed by hand, by a person or an agent: its card carries
`transcription: terms`, and each theorem that a claim or a page uses is restated
on a result page of its own and checked against the print. A converter's
transcription of such a work that is already held stays. The license audit
checks each held PDF for its transcription or a reason ([[tools]] "License audit
contract").

Each source digest in `library/` carries a **read status** identifying which
statements the corpus consumes and at what depth: **unread** means the consumed
statements have not been checked against the primary text; **claims checked**
means their hypotheses and statements were read clause by clause; **proof
partially verified** means the proofs of some of the consumed statements, or
named parts of them, were checked, with links to those checks and a statement of
what remains unchecked; **proof verified** means the proofs of the consumed
statements were checked, with links to those checks. Each source digest records
the read status of the statements the corpus consumes; a consumed statement with
no recorded read status is an open prior-art debt. A consumer of a merely
claims-checked result discloses that limitation where it uses it. A result page
can refine the source digest's coverage; it must not imply more coverage of its
source than the record establishes.

## Problems and claims

A problem is a folder under the mathematics wiki's `problems/` tree whose
`_index.md` is the problem page; the results claimed about it from outside the
project are claim pages in a `claims/` folder beside that page, one page per
claimant's result, named `<YYYY_MM_DD>_<claimant>.md` by the claim's date (for a
claim not yet public, the day its page was filed) and its claimant. When one
claimant has more than one public claim page for the same day, every one of them
takes a lowercase roman suffix, the first included, numbered from `_i` without a
gap up to at most `_x` (`2026_10_19_plasma_ai_i.md`,
`2026_10_19_plasma_ai_ii.md`, and so on); a lone page keeps the plain name. A
last word reads as a suffix only when it is `_i` or another page of the same day
and claimant has a suffix too, since a claimant's own name may end in such a
word. A page not yet public (`published: null`) carries a temporary name: its
filing day, with a suffix from `_i` when the plain name is taken or another
pending page of the claimant shares that day. The release renames it to the
release day and assigns the final suffixes. It renames a public page only when
its name gives a day later than the first day its result was public, and then to
that day. The one exception is the OpenAI mathematics release: its manuscripts
print dates from August to early October 2026, and its repository became public
on 6 October 2026, so its claims are dated 6 October 2026 and their pages, once
named for the printed dates, carry that day. The claim's date is the earliest
date the result was public, such as an arXiv posting or an online-first date
before the print issue. An arXiv claim is dated by the day its first version was
submitted, the date arXiv prints for it, also when arXiv announced that version
a day or more later; where that gap decides which of two claims is the earlier,
the claim pages concerned say so. No day or month is invented: where only the
year or the month is known, the name fills the rest with `01` (`1936_04_01` for
April 1936), and the claim page's `published` gives only what is known
(`1936-04`, not `1936-04-01`). The project's own theorems are claim cards
(`L<n>`) and keep their form. When one of them settles a problem, the problem
derives its standing like any other: a claim page names the project as claimant,
under the name it uses for itself, links the card under **Depends on.** and
lists only the evidence that exists, `formalized` when a landed Lean proof
checks the statement and `reviewed` only for an outside reviewer; without either
it stays `claimed`.

A problem page carries `status`, `claim` and `tags`. `status` is derived from
the claim pages: `solved` when an accepted claim of scope `full` settles the
problem, `claimed` when a pending full claim would settle it, else `open`.
`claim` names what the settling or pending full claims assert: `none`, `proved`,
`disproved`, `answered` (an answer that is neither a proof nor a disproof, such
as a value the question asks for), `independent`, or `contested` when pending
full claims disagree. A problem whose statement asks several questions may list
its definite ones as `parts`, short labels; a partial claim then names the parts
it settles under `settles`, labels from that list. A question is definite when
it says what counts as an answer: yes or no, a value, an order of magnitude or
an asymptotic formula. A question that asks only for unspecified information,
such as what can be said, a description, or an estimate with no target, is
open-ended: it is not a part, so it never blocks the standing, and the page text
records it with what is known about it and whom it is credited to. Such a
problem is also `solved` when accepted claims settle every part and `claimed`
when accepted and pending claims together settle every part, its `claim` the
settling claims' common value or `answered` when they differ across parts; a
part counts as settled only by claims that answer it, never by a reduction to a
finite check, and claims that answer one part differently disagree. A result
that the statement is not provable, or that it is not disprovable, is one-sided:
its claim page carries `not_provable` or `not_disprovable` with scope `partial`,
and on its own it leaves the problem, or the part it names, open; one of each,
accepted, settles the problem or that part as `independent`, and with one of
them pending it is `claimed`. `tags` lists the problem's tag strings; the
repository-specific section says where they come from. The problem page never
carries a hand-set standing: a problem without a claim page keeps a provisional
standing, which the schema check counts and, in its settled mode (the release
mode), fails, unless that standing is `open` with claim `none`, which needs no
claim page.

When a question asks for a value in terms of parameters and exhaustive search
already computes it for each input, another exact algorithm alone does not
settle the question. In Problem 278 one can try every choice of residues for any
given list of moduli. An algorithm for that maximum is a partial `answered`
claim. Use `decidable` when a finite check remains whose outcome would settle
the question, for instance when a proposed formula has been proved except for
finitely many cases.

A claim page carries `authors`, `status` (`claimed`, `accepted`, `rejected` or
`withdrawn`), `claim` (the problem values without `none` and `contested`, plus
`not_provable` and `not_disprovable`, which are always partial, and `decidable`,
a reduction to a finite check, which is always partial), `scope` (`full`,
`partial` or `conditional`), `evidence`, `published`, `submitted`, `claim_id`
when the site the claim was submitted to gave it one, `links` and, on a partial
claim of a problem that lists its parts, `settles`. `authors`, after `desc` and
before `status`, lists the authors the claim's publication credits with the
result, in the order printed, each name as the paper, preprint, book, post or
file prints it; a result first reported in someone else's paper or survey lists
the author it is credited to there. An organization or an AI system that the
publication prints as an author is listed as printed, as are the formal authors
a Lean file's header names; an AI system credited only with assistance is named
in the body. A work that prints no author's name lists the real name of the
person who posted it when that name is clearly tied to the posting account (a
note posted under its author's own account takes that person's name); a username
or account name is never listed, so when no real name is known `authors` is the
empty list `[]` and the body names the handle where there is one. A claim of the
project's own lists the project, under the name it uses for itself. The schema
check counts any claim page without `authors` in its summary line and, in its
settled mode, fails it. `evidence` lists the kinds of acceptance evidence in the
fixed order `reviewed`, `refereed`, `formalized`; an accepted claim lists at
least one, and its prose names who reviewed, naming a reviewer within the
project in the form the repository-specific section gives. `links` lists every
posting of the claimant's result as `{url, kind, date?}`, `url` first, `kind`
one of `paper`, `preprint`, `formalization`, `code`, `record` or `discussion`,
`date` the posting's date as `YYYY-MM-DD`, or `YYYY-MM` or `YYYY` when only the
month or the year is known. A link names an external commit only where the claim
relies on that exact content, as the external-version case of [[verification]]
"Exact subjects and durable evidence" states; a release, DOI or arXiv version is
preferred, and a link that only points at a project uses the project URL.
`published`, just before `submitted`, is the claim's date as the page name gives
it: the earliest day the result was public, a preprint, arXiv posting or forum
post included, and not the date a journal printed it, whose refereeing
`evidence` records as `refereed`. A public registration that describes the
result, such as a registry entry, counts as the day it was public. So does a
page of this repository: a result of the project that a public research or
theory page states with its proof is public from the day the release first
carried that statement. A claim page filed later is dated by that day, and its
**Dating.** paragraph gives the page and the place of the statement in it, the
day the claim page was filed, and, where a part of the claim is later than the
rest, which part has which day. It is written to the precision known:
`YYYY-MM-DD`, or `YYYY-MM` or `YYYY` when only the month or the year is known,
so that filling its missing parts with `01` gives the name's date. A claim not
yet public, such as the project's own unreleased result, has `published: null`,
and its page name carries the day the page was filed, which the check does not
compare; its `links` are `[]` or list only postings that will be public by its
release day, such as the project's formalization repository. On the day the
claim is made public, `published` becomes that day, the page is renamed to it
and its public postings are added. `links` is empty only while `published` is
`null`. `claim_id`, just after `submitted`, is the claim's id on the site the
claim was submitted to, so that the site can match the claim page to that claim;
it is absent unless the site gave one, never `null`, and no two claim pages
carry the same id. `submitted` is the date the claim was submitted to
erdosproblems.com, as a proof claim or a forum post, to erdosproblems.ai, as a
proof claim, or to the Palomar registry: the date its **Submission note** gives,
as `YYYY-MM-DD`, and `null` when no such submission is known. On this
repository's claim pages, `claim_id` is the claim's id on erdosproblems.ai.

The body of a claim page is a series of sections, each opening with a bold
label, in an order the pages share. **Claim.** comes first and states the result
as claimed, precisely, and how it bears on the problem. A **Submission note.**
follows it where the page has one, then **Covers.**, which says what the claim
settles and what it leaves. Then come, in no fixed order, **Depends on.**, what
the claim rests on (wikilinks to wiki pages, or to library result pages, which
the check reports with their read status and never counts toward the standing;
an accepted claim depends on no unaccepted wiki page, a `solved` problem page
counting as accepted); **Acceptance.** or **Standing.**, the evidence for the
claim's status or why it has none; **Formalization.**, a formal proof of the
result and whether it counts as `formalized` evidence; **Dating.**, how the
page's date was fixed; and sections of the page's own, such as **Claimant.**,
**Hypothesis.** or **Withdrawal.**. Every section is optional, except that the
check requires **Covers.** on a partial claim. The check reads **Covers.** and
**Depends on.** and no other section, at most one of each, and only where its
label opens a line. Unproven hypotheses are stated in prose. A model page is
`wiki/problems/additive_bases/E0032/claims/1998_01_01_ruzsa.md`.

Claims are scoped and valued against the statement the problem page shows, the
modified Statement where there is one: a theorem of the whole statement is
`full`, one on a narrower range is `partial`, and the claim value follows the
statement's polarity. A theorem on a narrower range is still `full` when a minor
technical completion extends its argument to the whole statement, such as a
check that its proof runs for a case its hypotheses exclude: the claim stays its
author's, its page records the completion, who supplied it and its warrant, and
its acceptance evidence covers the completion as well as the theorem. A
completion that needs a new idea is a claim of its own, and the theorem it
completes stays `partial`. A result that answers only the erdosproblems.com
wording keeps its claim page with `status` `rejected` and the reason "answers
the erdosproblems.com wording, not the modified Statement". A result that
answers only a variant, a reading or version of the problem that the problem
page sets aside, settles no instance of the problem. Such a result submitted to
erdosproblems.com or erdosproblems.ai as a claim keeps its claim page with
`status` `rejected`, the reason "answers a variant, not the Statement", and a
note that its mathematics answers the named variant and so does not settle the
problem. Every claim erdosproblems.com shows has a claim page, rejected if need
be, and so does every claim erdosproblems.ai publishes: the `claims` list of the
problem's read-only discussion endpoint
`https://erdosproblems.ai/api/v1/problems/<number>/discussion`, whose
`repoClaims` list mirrors this corpus's own claim pages and which does not list
a claim still awaiting the site's approval. Which of these claim pages a
presentation of the corpus displays is the presentation's choice. A result never
submitted as a claim, such as a theorem of the literature, has no claim page;
the problem page records it among its known results as answering the variant. On
a problem that asks for an order of growth or a best bound, a bound has a
partial claim page only when it improves the best established bound (accepted,
or published and refereed) that the problem page lists from before its date; a
pending claim's bound counts once it is accepted. A bound that does not improve
it is recorded among the page's known results. A submitted claim (one with a
`submitted` date) that does not improve it keeps its claim page, with `status`
`rejected` and the reason "does not improve the best known bound". A claim is
also rejected for an error found in this repository's own reading, on two
conditions: its claim page states the error, the step of the source where it
lies and why that step fails; and a second reader, who did not find the error,
confirms it in a filed record that the page links. The page then takes `status`
`rejected` with the reason "has an error" and keeps its account of the error.
Until the second reader has confirmed it the claim keeps its standing, and the
page states the doubt as a doubt. That a problem is falsifiable or verifiable is
a body note on an open problem, not a claim.

Acceptance lives on the claim page: a claim moves from `claimed` to `accepted`
only with the evidence it lists, and the problem's `status` and `claim` follow
by derivation. The `problem claims` gate leg checks the keys and their
vocabularies, the claim names and the `published` date each name gives, the
evidence order, the shape of `links` and `submitted`, the uniqueness of
`claim_id`, the **Covers.** and **Depends on.** paragraphs, the dependency rule,
the `parts` and `settles` labels and the derivation; the `problem-claims`
command runs the same check and, with `--write`, sets the derived values, both
over the problems `--problem` selects when it is given.

## Naming

Use underscores, never dashes. Authored file and folder names carry no commit or
digest; tool-owned names under `.convert/` are tool data. A record folder is
named by its role, with ordinals in subject order where one owner holds several
(`statement_fidelity/`, `statement_fidelity_2/`). Claim IDs are `L<n>`,
immutable and never reused; claim-shaped names belong only to claim directories
in theory.

Wikilinks resolve within one wiki root. `research/` and `theory/` share the
`wiki/` root, and `library/` is its sibling root; links between the two use the
wiki tool's external form (`[[../library/...]]`, `[[../wiki/...]]`), and other
cross-root references use relative Markdown links, checked by the reference
linter. Links woven between claims, literature, and research state why the
target matters. A claim mentioned as a **bare ID**, with no linked proof-chain
edge, supplies reading or interpretive context; any substantive consumption must
still be disclosed in `depends_on` and explained in the proof. Committed content
never depends on a machine-local path, a private working file, or a file absent
from the repository, and it names a committed file by path, never by commit or
digest; a record adds the date of its examination.

## Erdos-specific

The rules below are specific to this repository and hold in addition to the
shared text above; a sentence that differs from the shared text says that it
governs here.

### Layout

The mathematics wiki is the tree under `wiki/`. Its `problems/` pages record the
numbered problems and known progress; `theory/` holds precise project claims;
and `research/` holds approaches, drafts, explorations, and useful failed
attempts. The library beside it, the wiki under `library/` at the repository
root, holds sources and their canonical extracted results. This layout governs
here. The distinction is purpose, not maturity: an open proposition can belong
in theory, while an approach to it belongs in research. Source results retain
their canonical library homes and labels; project arguments have their own
native mathematical owners.

Prose names the tree under `wiki/` the mathematics wiki and by no other name.
"The corpus" means all the mathematics the repository holds, the library
included.

The separate wiki under `docs/` records repository rules and conventions. It
extends `AGENTS.md` and is read as needed for the work at hand. Update the
relevant guidance in the same change as the convention it describes. `AGENTS.md`
states the identity binding convention as convention 9 (Paths and dates, not
hashes).

Durable standalone helpers belong in `scripts/`; shared Python APIs and required
repository checks belong in `tools/`. The native kernel corpus lives in `lean/`
under [[lean_authoring]]; a proof that uses `native_decide` lives in the same
accepted closure and records its compiler assumption under [[compiler_trust]].
This placement governs here. Assignments, budgets, queues, and working notes
belong in local storage outside the retained corpus. Source citations and
mathematical verification records belong with the knowledge they support.

Claim-specific and research-specific checks live beside their owner in
`evidence/`, following [[evidence]]. Document their inputs, mathematical scope,
commands, and failure behavior. Library results need no wrapper claim to acquire
executable evidence. Required evidence and review records must resolve from an
ordinary clone, without depending on private files or another checkout. The
evidence layout in [[evidence]] governs here: the shared list of evidence homes
is the canonical shape, an owner creates only the parts needed, and the optional
`produce.py` discovery entry point may sit beside `main.py`.

PDFs, JSON data, gzip-compressed certificates, and plain-text review attachments
under `evidence/verify/` are evidence attachments, not wiki pages. The corpus
settings exclude these files from page naming and navigation; they remain
committed and linked from the relevant Markdown evidence page. Executable files,
evidence implementation folders, and disposable output are excluded from wiki
page navigation under [[math_authoring]].

### Problem pages

- **Name erdosproblems.com.** Corpus prose on every page, library and research
  included, names Thomas Bloom's site as erdosproblems.com and never as "the
  site", which a reader could take for this repository's own presentation at
  erdosproblems.ai; the bounty site is named Conjectures.io in the same way. A
  page or feature of the site, its curator, and a part of an entry in Bloom's
  catalog take the domain as a modifier: "the erdosproblems.com page, accessed
  2026-09-04", "the erdosproblems.com forum thread", "the erdosproblems.com
  proof-claims tab", "the erdosproblems.com curator", "the erdosproblems.com
  label", "the erdosproblems.com wording". Where no such noun follows, the
  possessive serves: "erdosproblems.com's own label", "erdosproblems.com's
  $f(n)$". The catalog as the author of its labels and wording is Bloom's
  catalog: "Bloom's catalog labeled the problem OPEN", "read as Bloom's catalog
  words it". "The catalog" alone is not used, since it could mean Bloom's
  catalog or the formal-conjectures catalog. The domain keeps its lowercase
  spelling at the start of a sentence too: "erdosproblems.com credits the result
  to ...". A quotation, a transcription, a filed record and code keep their own
  words, and "site" in another sense (another website, a lattice site, the sites
  of a proof) is unaffected.
- **The erdosproblems.com number is the problem's identity.** A problem is the
  folder `wiki/problems/<subject>/E<nnnn>/`, named by its erdosproblems.com
  number zero-padded to four digits (`E0570/` for Problem 570), whose
  `_index.md` is the problem page and whose `claims/` holds its claim pages as
  the shared section Problems and claims states; never renumber. Folders sit one
  level deep in area folders routed from the erdosproblems.com tags by
  `scripts/taxonomy.json`. The erdosproblems.com problem page is the first
  reference for the statement and remarks. The page's `tags` are the
  erdosproblems.com tags in the order erdosproblems.com gives them, each with a
  capital first letter, after the renames, drops and per-problem additions under
  `tag_edits` in `scripts/taxonomy.json`. The corpus's own prose records no
  prize amount; an amount stays only inside a quotation of a source, as the
  source prints it.
- **Every claim carries its source.** Cite the paper behind each result and each
  claim page, linking the result page under `library/` when one exists. Do not
  record a claim the sources do not support — the labels of Bloom's catalog were
  not always current, and erdosproblems.com itself warned that an "open" label
  might be stale, so check the literature before recording either way.
- **The project's results are credited to Plasma AI.** Plasma AI is the name the
  project uses for itself: a claim of its own lists `Plasma AI` as its author,
  and the corpus credits its own results and checks to Plasma AI, never to a
  person. The project has a claim page on each problem where it has a result on
  that problem's own question, whether or not the result settles the problem;
  the shared Problems and claims section states only the settling case, and each
  such page is filed under that section's scoping rules. No page names a member
  of the project's staff, by name or by login: a review or a sign-off is Plasma
  AI's, and a pending one reads "until Plasma AI signs off". A page may leave a
  name out, but it never says that a file says what it does not say: where a
  formalization file or a registry record names people as author or maintainers,
  the page says that it names members of Plasma AI's staff and that the
  formalization is Plasma AI's. A formalization repository of the project names
  people in its `authors` and `responsible_maintainers` fields until it has been
  submitted to the Palomar registry, which needs them, and names Plasma AI
  afterwards; so a page says what the published file named on the day it was
  read, gives that day, and is corrected when the file changes. A retained copy
  of such a file may carry "Plasma AI" in those fields; its index page then says
  in which fields the copy differs from the published file and that the
  published file names people there. A name printed as the author of a cited
  outside work stays. An agent reviewer is named by role and model, as
  [[verification]] "Independence and the assignment" states for review records.

#### Page layout

Begin the authored body, below the generated rows and the `***`, with Statement,
at most one second Statement labeled `**Statement (modified).**` directly below
it with its `**Notes.**` paragraph, any formulation qualification, Status,
Source, optional References, and Formalization, in that order. Use the bold
field labels emitted by `scripts/build_problems.py`; Statement may retain a
parenthesized convention qualification. The second Statement is the
erdosproblems.com wording with only the evidence-supported change, in its
notation, so that it reads word for word against the Statement above; Notes
state what fails in the erdosproblems.com wording, the change, the evidence with
its locators and, where Erdős's printed wording and the curator's reading
differ, both readings with their locators and the answer under each; they credit
results about the erdosproblems.com wording. The fields "Corrected formulation"
and "Answer to the corrected formulation" are not used. Status is the first
thing a reader sees after the Statement, so it tells a mathematician in a few
sentences what is known: who proved the deciding results, or, for work that is
not refereed and that this repository has not checked, who claims them, and what
they show, and for an open problem the best known progress. It agrees with the
derived standing in the frontmatter without restating it, and describes results
by what their authors proved, or, for work that is not refereed and that this
repository has not checked, by what they claim, not by this repository's
process: how a result was checked, its acceptance evidence and its review
history belong on its claim page, which Status may link. It carries no label of
Bloom's catalog unless the label is itself worth a reader's attention, as when
it disagrees with the literature. On 6 October 2026 erdosproblems.com stopped
showing problem labels and froze the comments in each problem's thread and its
proof claims (the curator's post
[Changes](https://www.erdosproblems.com/forum/thread/blog:9), 6 October 2026);
its general threads and its blog stayed open. A label of Bloom's catalog that a
page cites is therefore the label as it stood up to that date, a historical
record written in the past tense, and a problem thread's comments and proof
claims are a frozen archive as of that date. An access date of 7 October 2026 or
later dates the page's other content, never its label. The erdosproblems.com
statements, remarks, references, tags, prize, formalized-statement flag and
problem lists remain current; cite the remarks with the date they were read.
Preserve the exact formulation, status qualifications and source dates when
normalizing labels. Formalization may briefly point to a detailed later section.

Put one nonempty `## Current assessment` after this opening as the first
authored H2. Intervening prose or H3 content is permitted. Later mathematical
headings are flexible. The assessment records its actual scope or explicitly
identifies what remains unassessed; the heading alone supplies no review credit.

Legacy imports may retain the exact Progress and Known Results placeholder
sections, each saying `Not yet compiled.`, without an assessment section. This
exception applies only while that entire tail remains unchanged apart from line
endings, boundary whitespace and generated incoming-library navigation. An added
authored section ends the exception. New scaffolds use an explicitly unassessed
Current assessment instead. Generated navigation alone neither ends the
exception nor establishes assessed mathematics.

The opening is required on every problem page. The structural check under
[[tools]] checks these labels, order and assessment presence; it does not
certify the truth or completeness of the authored account. There is no separate
assessment roster or enrollment field.

#### Current assessment

Each reviewed problem page gives a compact current account of its exact
question, supported status and evidence, best known progress, remaining gaps
and, except as below, the scope of its status search and its compiled and
independently reviewed proof coverage. Use concise prose; a common content
requirement does not require an identical table or empty headings on every page.
Populate this account when reviewing the mathematics, not by copying an
unassessed imported label.

Write the account for a mathematician meeting the problem: what is known, who
proved it and how, why it matters, and what remains open, drawing on the
problem's research and library pages where they hold relevant mathematics.
Describe a result by what its authors proved and how it bears on the problem.
Where a work is not refereed and this repository has not checked its proof,
Status and this account say what it claims or states, never that the result
holds. Beyond those two words, the vocabulary of claims and acceptance is for
submitted proofs and stays on claim pages; a gap in this repository's own
checking or records does not, by itself, make a refereed published theorem
provisional, and a specific concern about a proof is explained as that concern.
A correction to the erdosproblems.com wording takes a sentence here, its full
account staying in the Notes. Keep repository bookkeeping out of the
mathematical account: the status search's scope and the proof coverage close the
section in a sentence or two, and version comparisons, file details, claim
counts and review history belong on claim pages and records. A problem settled
by an accepted claim needs neither closing note, since its claim page carries
both.

Lead with the erdosproblems.com formulation. The Statement is the
erdosproblems.com wording, verbatim. When that wording misrenders the problem
that erdosproblems.com and its sources mean, a modified Statement stands
directly below it with a Notes paragraph. It either corrects an unintended slip
(a dropped range whose failures are only boundary cases, a setting or convention
the sources assume, or a misprint the poser's own words contradict) or gives the
precise reading of an ambiguity a source fixes. The page leans toward the
rulings of the erdosproblems.com curator: the status label, the commentary and
the curator's replies in the problem's thread. Where Erdős's printed wording and
the curator's reading differ, the page follows the curator, with a modified
Statement of that reading and Notes that explain the discrepancy fully: the
printed wording and the curator's reading, each with its locators, and what each
answers. The standing judges the lowest statement shown. A reading that neither
a source nor the curator fixes is discussed in the content, each reading with
its evidence and its answer; such a problem is settled only when every reading
is settled the same way, and mixed outcomes leave it open. A later theorem alone
does not justify a correction, and the deliberate restatements in Bloom's
catalog are the problem. Distinguish material subquestions and variants. An
unassessed question is not thereby open.

Separate current progress from historical or adjacent results. A retained source
addition needs an authored explanation and result link on each problem page
whose mathematical account it changes. Add neutral derived incoming-library
navigation when incoming links exist, and omit it when empty. It may include
mentions that explain why a theorem does not apply. The generated navigation is
not progress, proof coverage or review credit; do not edit its generated rows by
hand.

#### Mathematical status

Every problem page carries `status`, `claim` and `tags`, derived and checked as
the shared section Problems and claims states. The label of Bloom's catalog
(open, proved, disproved, solved, decidable, verifiable, falsifiable, not
disprovable, not provable, independent) is not the page's standing. A page may
record it in the optional frontmatter key `erdosproblems_label`, as
erdosproblems.com showed it up to 6 October 2026: in lowercase, with the Lean or
formalized qualifier it printed beside it (`open`, `proved (Lean)`). The key is
added as a page's Status is rewritten, not filled in across the corpus, and
`scripts/build_problems.py` writes it on a page it creates from a record that
carries the site's label; the schema check reads only its vocabulary, and it
never enters the derived standing. A page that cites the label in prose, under
Page layout, gives it with its qualifications as the label up to that date. A
settled label is a claim page whose acceptance the evidence shows (a solved
label is the claim value `answered`), `decidable` is a partial claim (a
reduction to a finite check) on an open problem, the labels not provable and not
disprovable are one-sided partial claims that leave the problem open on their
own (the generator maps them to open with claim `none`), and `verifiable` and
`falsifiable` are body notes. The standing concerns the statement the page
shows, the modified Statement where there is one. Explain partial resolutions,
conditional results, and different standings of subquestions in the body and on
the claim pages. Keep Lean and formalization qualifications there too; a formal
proof of a weaker statement does not resolve the original question. Compilation
and review progress are separate from mathematical standing.

Maintain the claim pages and the supporting body explanation together. Cite the
status-defining source and version, and record unresolved contradictions.
Imported labels do not imply a completed literature review. Before treating a
problem as an open research target, search beyond erdosproblems.com: primary
papers and preprints, author pages, and recent research announcements, including
X. Follow announcements to the actual arguments and acceptance evidence. An X
post is never cited or linked. Follow it to the paper, preprint or argument it
announces and cite that as an ordinary source; naming X in the search scope is
allowed. Record the search scope and outstanding claims; an erdosproblems.com
label or a failure to find a solution alone does not establish openness.
Distinguish authors' proof claims, community acceptance, and independent proof
review.

Before a claim page moves from `claimed` to `accepted`, identify evidence of
acceptance and list its kinds under `evidence`. Refereed publication or
documented independent acceptance suffices. Journal publication, a reproof by
this project, and agreement by Bloom's catalog or the formal-conjectures catalog
are not individually required when acceptance is otherwise documented. This
project's own review or check of an outside proof is reported on the claim page
as coverage, saying what it covered and how it was graded, and the claim stays
`claimed`, its acceptance pending, until the project's reviewer signs off. Keep
any specific unresolved proof dispute prominent. A theorem statement in a
manuscript is not sufficient by itself: such a claim stays `claimed`, and the
problem's `status` stays `claimed` with it. Source-supported standing, local
proof coverage and formal verification remain distinct. A provisional standing
retained from the erdosproblems.com label, on a problem with no claim page yet,
still needs the qualifications above; unless it is `open`/`none`, the schema
check counts it and fails it in its settled mode, and it certifies nothing.
Project-authored resolutions require the independent whole-conclusion and
exact-formulation scrutiny in [[verification]] before acceptance as project
solutions.

A claim page with an erdosproblems.com or erdosproblems.ai proof claim, a
claimant's forum post that the page cites, or a Palomar registry link carries a
`**Submission note.**` directly after its Claim section. The note quotes the
claimant's own post in full, after a lead-in naming the source, the account and
the date and, where the source records them, the erdosproblems.com AI field or
the tools an erdosproblems.ai claim lists, as written; identical texts appear
once, and another claimant's entry is not quoted. Where the post's body is the
text of a whole work that a library card records, the note quotes the post's
title and the work's opening (its title, authors and abstract), says that the
body is that work, and names the card: a note reproduces no more of a work than
its card may quote. A rejected claim page that answers the erdosproblems.com
wording rather than a modified Statement opens its `desc` with the reason:
"Correct, but answers the erdosproblems.com wording (...), not the modified
Statement" when the rejected result is itself accepted (reviewed, refereed or
formalized), and "Answers the erdosproblems.com wording (...), not the modified
Statement" otherwise. A rejected claim page whose bound does not improve the
best known bound opens its `desc` the same way: "Correct, but does not improve
the best known bound (...)" or "Does not improve the best known bound (...)",
the parentheses naming that bound and its source. A rejected claim page that
answers a variant opens its `desc` the same way, with "Correct, but answers a
variant (...), not the Statement (...)" or "Answers a variant (...), not the
Statement (...)", the parentheses naming the variant and the page's reading. A
claim page rejected for an error found here opens its `desc` with "Has an error
(...)", the parentheses naming the step that fails.

### Library

- **One folder per source.** `library/<subject>/author_year_slug/` holds the
  source, an `_index.md` — the source card — whose desc is the library's catalog
  entry and whose body is the digest, and one page per extracted result. The
  source is its PDF when one exists, named after the folder
  (`author_year_slug.pdf`) or after the folder and its edition
  (`author_year_slug_arxiv_v2.pdf`), with its markdown transcription beside it
  at the PDF's stem (`author_year_slug.md`, `author_year_slug_arxiv_v2.md`)
  unless the card's `transcription` key records why not ("Library cards"). When
  no PDF exists — a web page, a forum answer — that markdown file is the source
  itself and records the URL.
- **Conversion sidecars sit beside the PDF.** An arXiv source may carry
  `.arxiv/` (the record of the arXiv version held), `.tex/` and `.html/` (its
  extracted source and rendered pages) in its folder. A source bundle from
  outside arXiv may sit in `.tex/` the same way, without an `.arxiv/` record,
  with its terms recorded on the card. `.convert/` holds the working output of
  the maintainers' PDF-to-Markdown converter, which is not distributed with the
  repository: its renderings and each work's records (state file, ledger, review
  notes and repair page payloads). Of these only the `.arxiv/` record is
  tracked, since the license audit reads it ([[tools]] "License audit
  contract"), and it is never edited by hand. The others are working files: the
  root `.gitignore` ignores them, so a clone has none. The maintainers' tools
  rebuild them in the checkout where they run, and a bundle from outside arXiv
  is fetched again from the release its card cites. The converter's records stay
  in the checkout where it ran. A converter run in a fresh clone finds no record
  for a canonical, so it treats a tracked canonical as curated and never
  replaces it without a deliberate re-conversion. The generated exclude list in
  `library/.wiki/settings.json` (regenerated by
  `scripts/build_wiki_excludes.py`) keeps the canonical `<stem>.md` beside each
  `<stem>.pdf` and `.convert/` out of the library wiki. The canonical and the
  `.arxiv/` record land byte-exact: pre-commit's rewriting hooks skip them. The
  canonical `<stem>.md` beside each PDF is a faithful conversion of the paper:
  the one place the paper's own words are kept in full, distinct from the card
  and result pages written in the corpus's own words. A hand-made transcription
  already at that name is kept as it stands. A colophon, the publisher's notice
  printed on a paper's pages, is never removed from a transcription by hand;
  where the sources of a held file's license terms disagree, the order that
  `library/_index.md` gives decides which term governs. Since the converter is
  not distributed, a contributor supplies that transcription by hand, in
  Markdown faithful to the PDF, and only for a work the library holds under an
  open license.
- **Result pages take the paper's own label.** `theorem_1`, `lemma_2_3`,
  `corollary_4`; `conjecture_p30` for an unnumbered statement on page 30; a
  descriptive name such as `main_theorem` when the paper gives none. Each page
  carries a `title:`, a one-sentence desc, the precise statement, a proof
  pointer or sketch, the results it depends on, and a "Bears on" list linking
  the problem pages it concerns.
- **Result pages are written here, not copied.** State the result in the
  corpus's own words with the paper's hypotheses and ranges intact, point to the
  proof or sketch it in the corpus's words, and quote at most a short attributed
  phrase where the exact wording matters. A quotation, here or on any page,
  gives the print's words exactly within its quotation marks and marks each
  misprint it keeps with [sic]. Digests and a card's Bears-on rows follow the
  same rule; only the PDF and a transcription beside it carry the paper's text.
- **The PDF is canonical.** Result pages cite it by page and theorem number, and
  when a transcription disagrees with the PDF, the PDF wins.
- **Identify source versions.** When the published paper or a later manuscript
  changes a source's statements, proofs, or labels, retain the earlier PDF under
  a version-specific filename. Put the selected canonical version at the
  folder-name PDF path and identify both versions in the digest. Result
  citations name the version actually used; never attach one version's labels to
  another version's PDF. Preserve substantive differences and corrections
  explicitly.
- **A result has one canonical page.** Link its statement and proof wherever
  they are used rather than duplicating them across problem pages.
- **File sources by subject.** The immediate folders under `library/` use the
  categories in `scripts/taxonomy.json`, matching the problem folders. Choose
  one primary home from the source's mathematical subject; retain one globally
  unique source slug and one canonical copy. Broad sources can use a broad
  category such as `number_theory`. The filesystem records that choice; the
  generator never moves a source or infers its primary home.
- **Cross-reference other relevant subjects.** Each category's `_index.md` lists
  its own sources through wiki-generated child rows. Its managed body
  cross-references sources filed elsewhere when supported by explicit problem
  links in their digests or result pages, or by reciprocal problem citations.
  The generator reads authored bodies below `***`, so navigation adds no
  memberships. It validates linked destinations and rejects duplicate source
  slugs and flat source folders. A source without a problem relationship remains
  visible in its primary home. Add meaningful problem links to support further
  cross-references; do not duplicate a source to make it appear twice.

Reading depth here is recorded per consumed result, on the result page or in the
consuming review record, in the four-level vocabulary of the shared Library
cards section; Premises and source boundaries under [[verification]] lists what
that record identifies for each consumed result. That per-result record governs
here over the shared Library cards sentences that each source digest carries and
records the read status: a source card without a read status is not itself a
prior-art debt; a consumed result whose depth is recorded nowhere is.

A result page gives its read status in a paragraph that opens with the bold
label `**Read status` or `**Read depth` (`**Read depth.**`,
`**Read status: claims checked.**`), or in the first paragraph under a heading
that opens "Read status" or "Read depth" (`## Read depth`). The claims check
reads it there for each claim page that depends on the result page, and reports
that paragraph's first sentence ([[tools]] "Problem-claims scope").

#### Source identity and local artifacts

For a new or revised source, make its author, title, stable bibliographic
identifier when available, selected version, and local artifact clear in the
digest. Multi-version or ambiguous sources also need a compact local-artifact
list linking each retained file and explaining its version, role, and material
differences. Result locators identify the artifact actually used; give a page or
label mapping when versions differ. Text extraction and transcriptions are
reading aids, not interchangeable primary versions.

Keep source slugs and result paths stable when version labels change. Record
aliases separately from identity. A matching file hash is evidence of identical
bytes, not sufficient reason to merge source homes without checking their
identity, annotations and incoming links. Preserve substantive annotations and
review the old-to-new mapping when consolidating a confirmed duplicate.

A held source's provenance line — the download URL — is optional here: a card
carries it when it is known, and a card without one is not a defect. This
optional line governs here over the shared Library cards sentence that describes
every held source.

A page-range extract, excerpt, or local typesetting the repository produced
carries no provenance line of its own; the card of the downloaded volume or
source file supplies it.

Regenerate subject indexes after changing these relationships or the taxonomy:

```bash
uv run --no-sync python scripts/build_library_subjects.py
uv run --no-sync wiki update --path wiki
uv run --no-sync wiki lint --path wiki
uv run --no-sync wiki update --path library
uv run --no-sync wiki lint --path library
```

Use `--check` to detect stale indexes without writing, or `--wiki <path>` and
`--library <path>` to target another checkout's two roots. The script replaces
only the blocks between `<!-- BEGIN library subjects -->` and
`<!-- END library subjects -->`. Do not edit those blocks by hand. Existing
frontmatter, headings, generated wiki navigation, and notes outside the blocks
are preserved. Fix a listing by correcting the underlying source/problem links.
Unexpected old category pages require inspection when changing the taxonomy; the
script does not delete them.

The incoming-library generator reads authored links from canonical source pages
and writes only the block between `<!-- BEGIN problem library links -->` and
`<!-- END problem library links -->` on a problem page. It omits empty blocks.
Its generated links do not establish reciprocal authored citations or subject
membership.

Both source-link generators read current mathematical pages, including nested
chapters and independent reports under `evidence/verify/`. They skip `assets/`,
`util/`, and `output/` folders beneath `evidence/` and `__pycache__/`. Exact
review snapshots are opaque attachments, not current source pages: their old
links cannot create incoming navigation or source memberships. They are the
reviewed bytes, edited only as convention 9 allows for filed records, each edit
listed on the record's index page; records name them by path. The pre-commit
hooks stay off the evidence records by the top-level exclude of
`.pre-commit-config.yaml`, which the gate reads and applies as pre-commit does:
an `evidence/` folder's `assets/`, and its `verify/` apart from the Markdown
report pages, never reach a fixer, so automatic formatting cannot alter them.

When source/problem relationships change, explicitly select every affected
problem, including newly linked destinations without a managed block. Run the
incoming-library writer for those selections before subject indexes and wiki
update, repeating `--problem` as needed:

```bash
uv run --no-sync python scripts/build_problem_library_links.py --problem E0199
uv run --no-sync python scripts/build_library_subjects.py
uv run --no-sync wiki update --path wiki
uv run --no-sync wiki lint --path wiki
uv run --no-sync wiki update --path library
uv run --no-sync wiki lint --path library
```

Use the same selections when running the gate. Reserve `--all` for an
intentional all-problem regeneration; see [[tools]]. Both generators accept
`--wiki <path>`, `--taxonomy <path>`, and a read-only `--check`; the incoming
generator requires an explicit selected or all-problem scope. Fix its rows by
editing the underlying authored links, never the managed block.

### Project claims

The mathematical areas include `ramsey_theory`. New precise project propositions
live under `wiki/theory/<area>/L<id>_<slug>/`. Use a mathematical subject and
add deeper organizing folders when useful. Each claim directory has one
`_index.md` with the matching immutable `id: L<n>`; organizing directories have
no claim ID, and claims do not nest inside claims. Coordinate allocation before
adding a claim; never reuse an ID. Moving a claim preserves its ID and repairs
its links.

An E-number identifies the erdosproblems.com problem, not a local proposition.
One problem can concern several claims, and one claim can bear on several
problems. A source theorem stays on its canonical library page, even when
reviewed or formalized. Do not create duplicate claim wrappers for literature
results. A distinct project deduction, correction, or specialization may merit a
claim; explain its relationship to the source and linked problems.

A claim index carries ordinary wiki metadata plus `id`, `statement` (the exact
proposition and conventions), `status` (`open`, `proved`, or `refuted`), and
`depends_on` (a YAML sequence of consumed local L-claim IDs, `[]` when none). A
proved or refuted claim requires an integer `tier`; an open claim has none. Add
`lean` only for an identified native declaration under [[lean_authoring]]. The
optional `standing: stale` marks verification invalidated by a changed or
unsupported premise. The optional `assumes: compiler`, defined under Claims
above, marks a Lean proof whose audit admits compiler axioms under
[[compiler_trust]]; it requires `lean` to name the claim's own proof declaration
and is independent of `tier` and `status`. These fields do not change a
problem's status or a source's reading coverage. These field definitions govern
here.

Use `_proof.md` when a proof is recorded and `_refutation.md` when there is a
disproof or a defect in the supplied argument. The latter names what failed: an
invalid proof does not refute its statement. The original argument and its
refutation can coexist as identified records. Supporting mathematical pages and
local evidence are added only when needed; a noncomputational proof needs no
artificial checker.

The body explains significance, current standing, verification instructions, and
remaining mathematical obligations, with links to relevant research. Keep this
account current in place. Detailed tactics belong in the research sketch;
unresolved mathematical gaps remain visible until discharged or the argument is
replaced. A closed claim with no remaining obligation says so briefly. This body
contract governs here, with no required `## Roadmap` heading.

`depends_on` records actual L-to-L consumption, not context or shared subjects.
Identities must resolve uniquely; self-dependencies and directed cycles are
invalid. Conditional hypotheses belong in the mathematical account, not in a
circular proof dependency. Explain each dependency's role and specialization in
the argument. Disclose references to another claim's definitions or formal
statement vocabulary too, distinguishing them from reliance on that claim's
truth. Namespace use alone confers no tier requirement; [[verification]] governs
the actual premises. Source premises use exact canonical result citations and
the nonrecursive source policy in [[verification]]; they do not require L
wrappers. Read statements and proof sites as well as metadata when assessing a
changed premise. The graph does not exhaust source dependencies or effects on
consumers. This disclosure rule governs here.

#### Claim scrutiny

The numerical tiers apply to native claims with the evidence required by
[[verification]]:

- `0`: author-recorded proof or refutation, without independent acceptance.
- `1`: the whole claim survived independent, fresh-context adversarial review,
  accepted by a grader distinct from the author and reviewer.
- `2`: a local Lean proof passing the axiom audit, with any compiler axioms
  recorded as `assumes: compiler`, plus an independently graded audit that the
  formalization matches the whole mathematical statement.

Open claims have no tier. Authors may record completed arguments at tier 0; they
cannot promote their own work to tier 1 or tier 2. Existing review labels,
source results, and reported builds are not automatically converted into tiers.
A claim's `proved` status at tier 0 records a complete author-supplied argument;
it does not supply independently accepted proof coverage or community
acceptance. New research follows the selective-review rule in [[verification]];
completing or sharing an intermediate argument does not automatically require an
audit. A new project proof or disproof claimed to resolve an erdosproblems.com
problem needs independent whole-conclusion scrutiny before acceptance as a
project solution. Literature-compilation proof coverage retains its separate
review obligations. A narrower Lean result is partial formal coverage, not a
tier-2 warrant for the enclosing claim. These tier definitions and this
acceptance rule govern here.

Generated views and claim-to-Lean reference checks are separate generated
tooling. `wiki/lemmas.md` (the ledger) and `wiki/standing.md` (the compact
standing table: readable claim name, area, status, tier, Lean declaration,
without the statements) are generated from claim frontmatter by `erdos ledger` —
hand-written sources, generated views; the gate is regenerate-and-diff-empty.
`erdos ledger --check` and `erdos claim-check` validate their consistency under
[[tools]]. They check current identity uniqueness, dependencies and declaration
references, not historical nonreuse or mathematical truth. Coordinate every
allocation, and check the Git history before allocating an ID that looks unused,
since removed claims keep their IDs. Do not hand-maintain a second claim roster
or infer coverage from a scaffold. These checks govern here.

The reference linter of this repository is `erdos claim-check`, the manifest
join: it gates every manifest `depends` id against the claim page's
`depends_on`, joins the manifest's compiler axioms to the card's
`assumes: compiler` in both directions, and validates every present `lean` pin
against the claim's own manifest surface at every tier, so a pin that names no
surfaced declaration, which the shared text leaves to source grep, fails here.
It follows no link to disk; the gate's `reflint` leg (`erdos reflint`) resolves
every inline Markdown link on disk, cross-root links included, and each wiki leg
of `erdos gate` reads `wiki lint --json` and fails on a stale-link note.

### Research

`wiki/research/` is free-form. Working notes, drafts, and explorations take the
shape their work needs. Sustained attacks maintain editable proof sketches under
[[research]], with their target, supported implications, provisional premises,
and gaps visible. Choose homes and optional metadata for the mathematical
approach. Distinguish established results, author-recorded arguments,
conjectures, and incomplete arguments in the prose. Write self-contained
accounts with their required native evidence; cite source literature by its
ordinary bibliographic identity. Use [[weaving]] to explain mathematical
relationships without duplicating canonical results.

### Authoring and checks

The three wiki roots, `wiki/`, `library/` and `docs/`, have separate indexes and
wiki settings. Always name the affected root with `--path wiki`,
`--path library` or `--path docs` when maintaining them. After adding, moving,
or removing pages, run `wiki update` then `wiki lint`; both must come back
clean. A change to the shared layout requires both on every root.

The tool owns frontmatter `name`, the H1, and index link blocks. Author the
`desc` and body below `***`, use `title:` for a display title, and never
hand-edit a link row. `scripts/build_problems.py` defaults to the `wiki/` root;
it creates missing problem folders and moves changed placements, claims and all,
without rewriting existing page content.

**LaTeX pages are formatted by hand.** The mdformat hook excludes the problem
folders `wiki/problems/*/E<nnnn>/` (the problem page and its claim pages),
`library/`, `wiki/research/`, and `wiki/theory/` because it escapes LaTeX. Wrap
prose at 80 columns yourself and write display math as `$$` blocks on their own
lines. The hook also excludes the generated `wiki/lemmas.md` and
`wiki/standing.md`, which must regenerate to an empty diff under
`erdos ledger --check`. The area indexes under `wiki/problems/` and the
repository guidance wiki remain formatter-owned.

Run `pre-commit run --all-files` after the wiki checks. Formatting and link
checks establish structural consistency; mathematical claims require
source-based verification. See [[evidence]] for proof-scope labels, source
corrections, independent review, formalization, and unpublished-research
records. [[math_authoring]] explains page mechanics; [[tools]] documents the
repository checks and their limits.
