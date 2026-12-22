"""Scope-capture scan for the statement file of the Problem 361 formalization.

The statement file opens the namespaces `MeasureTheory`, `Filter`, `Set` and
`Erdos361.W0Contract`, and the scoped notations of `BigOperators` and
`Topology`. Lean resolves a name that the current namespace does not declare
against the root namespace and every opened namespace together, and an `open`
also switches on the scoped notations and scoped instances of the namespace. So
the same text could reach another constant than the one a reader expects. This
program reads Lean source as text, runs nothing from it, and reports:

1. for each name the target definitions use without the namespace that declares
   it, every declaration or exported alias in the Mathlib and Lean core sources
   whose full name Lean would consider (the name at the root, or under an
   opened namespace), and the order dual an attribute could generate it from;
2. for each name the target writes with a namespace, any declaration of the
   same dotted name beneath an opened namespace;
3. every scoped notation of the opened namespaces whose first atom is a token
   of the target's terms;
4. every scoped instance of the opened namespaces.

A protected declaration is listed but is no candidate: `open` does not make it
reachable by its short name.

Usage:
    python3 -I grader_scope_capture.py [--self-test] [--list] \
        <Challenge.lean> <mathlib root> <lean root>

`<mathlib root>` holds the folder `Mathlib`; `<lean root>` is Lean's `src/lean`.
Exit status 0 when each name has exactly its expected candidates and no scoped
notation starts with a token of the target, 1 otherwise. With --self-test the
program also plants three clashes in memory and requires each to be reported.
With --list it prints every scoped notation it found.

Limits. It reads declarations that source text names: a name that only a macro
or an attribute generates is not seen, apart from the order duals of item 1.
It reads Mathlib and Lean core only, not Mathlib's other dependencies.
"""

import os
import re
import sys

OPENED = ("MeasureTheory", "Filter", "Set", "Erdos361.W0Contract")
SCOPED = OPENED + ("BigOperators", "Topology")
OWN = ("Erdos361.Final", "Erdos361.W0Contract", "Erdos361")

# Names the target definitions use without the namespace that declares them,
# each with the full names it is expected to reach, and no other.
SIMPLE = {
    "volume": {"MeasureTheory.volume"},
    "sSup": {"sSup"},
    "max": {"max"},
    "Tendsto": {"Filter.Tendsto"},
    "atTop": {"Filter.atTop"},
    "envelope": {"Erdos361.W0Contract.envelope"},
}
# Order duals: an attribute can generate a name from its dual.
DUAL = {"sSup": "sInf", "max": "min", "atTop": "atBot"}
# Names the target writes with a namespace.
QUALIFIED = (
    "Set.Icc", "Set.Ioo", "Set.range", "Finset.Icc", "Finset.range",
    "Finset.card", "Nat.find", "Nat.floor", "Nat.AtLeastTwo",
    "Nat.instAtLeastTwoHAddOfNat", "Nat.instNeZeroSucc",
    "Nat.not_dvd_of_pos_of_lt",
)
# Lean names an anonymous instance itself; such a name is in no source text.
AUTO_NAMED = {"Nat.instAtLeastTwoHAddOfNat"}
# The two scoped notations the target is meant to use.
EXPECTED_NOTATION = {("Topology", "𝓝"), ("BigOperators", "∑")}

DECL = re.compile(
    r"^\s*(?:@\[[^\]]*\]\s*)*"
    r"((?:(?:private|protected|noncomputable|nonrec|unsafe|partial|public|meta|scoped|local)\s+)*)"
    r"(def|theorem|lemma|abbrev|instance|structure|class|inductive|opaque|axiom|alias|irreducible_def"
    r"|class\s+inductive|class\s+abbrev)\s+([^\s:({\[⦃]+)"
)
NAMESPACE = re.compile(r"^\s*namespace\s+(\S+)")
SECTION = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)?(?:(?:public|private|noncomputable|meta)\s+)*section\b\s*(\S*)")
END = re.compile(r"^\s*end\b\s*(\S*)\s*$")
EXPORT = re.compile(r"^\s*export\s+(\S+)\s*\(([^)]*)\)")
SCOPED_IN = re.compile(r"\bscoped\s*\[([^\]]+)\]\s*(.*)")
SCOPED_KW = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)*scoped\s+(.*)")
ATOM = re.compile(r'"([^"]*)"')
NOTATION_KW = ("notation", "notation3", "infix", "infixl", "infixr", "prefix", "postfix",
               "macro", "syntax", "macro_rules", "binder_predicate")


def target_terms(path):
    """The statement file without comments and without attribute syntax."""
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    out, i, depth = [], 0, 0
    while i < len(text):
        two = text[i:i + 2]
        if two == "/-":
            depth, i = depth + 1, i + 2
        elif two == "-/" and depth:
            depth, i = depth - 1, i + 2
        elif depth:
            i += 1
        elif two == "--":
            while i < len(text) and text[i] != "\n":
                i += 1
        else:
            out.append(text[i])
            i += 1
    text = re.sub(r"@\[[^\]]*\]", " ", "".join(out))
    return "\n".join(l for l in text.split("\n") if not l.startswith("attribute"))


def scan(root, top_folders, declared, notations, instances, counts):
    """Walk the Lean files under root/<top folder> with a namespace stack."""
    for top in top_folders:
        for folder, _dirs, files in os.walk(os.path.join(root, top)):
            for name in sorted(files):
                if not name.endswith(".lean"):
                    continue
                path = os.path.join(folder, name)
                rel = os.path.relpath(path, root)
                counts["files"] += 1
                stack = []  # ("ns" | "sec", name)
                with open(path, encoding="utf-8", errors="replace") as handle:
                    for number, line in enumerate(handle, 1):
                        counts["lines"] += 1
                        match = NAMESPACE.match(line)
                        if match:
                            stack.append(("ns", match.group(1)))
                            continue
                        match = END.match(line)
                        if match:
                            if stack:
                                stack.pop()
                            continue
                        match = SECTION.match(line)
                        if match:
                            stack.append(("sec", match.group(1)))
                            continue
                        if line.strip() == "mutual":  # closed by an `end` of its own
                            stack.append(("sec", "mutual"))
                            continue
                        prefix = ".".join(n for kind, n in stack if kind == "ns")
                        match = EXPORT.match(line)
                        if match:
                            for short in match.group(2).split():
                                full = (prefix + "." if prefix else "") + short
                                declared.setdefault(full, []).append(
                                    (rel, number, "export of " + match.group(1), False))
                        match = DECL.match(line)
                        if match:
                            modifiers, kind, short = match.group(1).split(), match.group(2), match.group(3)
                            if short.startswith("_root_."):
                                full = short[len("_root_."):]
                            else:
                                full = (prefix + "." if prefix else "") + short
                            if "private" not in modifiers:
                                declared.setdefault(full, []).append(
                                    (rel, number, kind, "protected" in modifiers))
                        where, rest = None, None
                        match = SCOPED_IN.search(line)
                        if match:
                            where, rest = match.group(1).strip(), match.group(2)
                        else:
                            match = SCOPED_KW.match(line)
                            if match:
                                where, rest = prefix, match.group(1)
                        if where in SCOPED and rest is not None:
                            words = rest.replace("(", " ").split()
                            head = words[0].split(":")[0] if words else ""
                            if head in NOTATION_KW:
                                notations.append((where, rel, number, ATOM.findall(rest), rest.strip()))
                            elif "instance" in rest:
                                instances.append((where, rel, number, rest.strip()))


def tokens_of(text):
    """Every run of symbol characters in the text, with each of its substrings."""
    found = set()
    for run in re.findall(r"[^\sA-Za-z0-9_.'\u03b1-\u03c9\u2115\u211d]+", text):
        for size in range(1, len(run) + 1):
            for start in range(0, len(run) - size + 1):
                found.add(run[start:start + size])
    found.update(("if", "fun", "then", "else"))
    return found


def reachable(declared, full):
    """True when some declaration of this full name is not protected."""
    return any(not protected for _rel, _number, _note, protected in declared.get(full, []))


def report(declared, notations, instances, counts, text, say, list_all=False):
    failures = 0
    say("scanned %d files, %d lines" % (counts["files"], counts["lines"]))
    say("1. candidates for each name the target uses without its namespace:")
    for short, expected in SIMPLE.items():
        if not re.search(r"(?<![\w.])" + re.escape(short) + r"(?![\w])", text):
            say("   UNUSED    %s is not in the statement file" % short)
            failures += 1
            continue
        candidates = [short] + [ns + "." + short for ns in OPENED + OWN]
        own = {"Erdos361.W0Contract.envelope"} if short == "envelope" else set()
        found = {c for c in candidates if reachable(declared, c)} | own
        ok = found == expected
        failures += 0 if ok else 1
        say("   %-9s %-9s reaches %s" % ("ONLY" if ok else "CLASH", short, ", ".join(sorted(found)) or "nothing"))
        for full in sorted(found):
            for rel, number, note, _p in declared.get(full, [("the statement file", 0, "def", False)])[:3]:
                say("             %s  <-  %s:%d  %s" % (full, rel, number, note))
        for full in candidates:
            if full in declared and not reachable(declared, full):
                say("             %s is protected: no candidate" % full)
        dual = DUAL.get(short)
        if dual:
            under = [ns + "." + dual for ns in OPENED + OWN if ns + "." + dual in declared]
            wrong = [full for full in under if reachable(declared, full)]
            for full in under:
                rel, number, note, protected = declared[full][0]
                say("             dual %s  <-  %s:%d  %s%s" % (
                    full, rel, number, note, " (protected: no candidate)" if protected else ""))
            if not under:
                say("             dual %s under an opened namespace: none" % dual)
            failures += 1 if wrong else 0
    say("2. names the target writes with a namespace, redeclared under an opened namespace:")
    for name in QUALIFIED:
        if name in AUTO_NAMED:
            note = " (the name Lean gives an anonymous instance; not searched at the root)"
        elif name in declared:
            note = "  <-  %s:%d" % declared[name][0][:2]
        else:
            note = " NOT FOUND at the root"
            failures += 1
        clashes = [ns + "." + name for ns in OPENED + OWN if ns + "." + name in declared]
        say("   %-9s %s%s%s" % ("CLASH" if clashes else "ONLY", name, note,
                                "; also " + ", ".join(clashes) if clashes else ""))
        failures += 1 if clashes else 0
    say("3. scoped notations of %s: %d found" % (", ".join(SCOPED), len(notations)))
    target_tokens = tokens_of(text)
    for where, rel, number, atoms, rest in notations:
        first = atoms[0].strip() if atoms else ""
        hit = bool(first) and first in target_tokens
        if hit:
            expected = (where, first) in EXPECTED_NOTATION
            say("   %-9s [%s] %s:%d  %s" % ("EXPECTED" if expected else "CAPTURE", where, rel, number, rest[:100]))
            failures += 0 if expected else 1
        elif list_all:
            say("   other     [%s] first atom %r  %s:%d" % (where, first, rel, number))
    say("4. scoped instances of the opened namespaces: %d found" % len(instances))
    for where, rel, number, rest in instances:
        say("   [%s] %s:%d  %s" % (where, rel, number, rest[:100]))
    return failures


def main(argv):
    self_test = "--self-test" in argv
    list_all = "--list" in argv
    args = [a for a in argv if a not in ("--self-test", "--list")]
    if len(args) != 3:
        print(__doc__)
        return 2
    text = target_terms(args[0])
    declared, notations, instances = {}, [], []
    counts = {"files": 0, "lines": 0}
    scan(args[1], ("Mathlib",), declared, notations, instances, counts)
    scan(args[2], ("Init", "Std", "Lean"), declared, notations, instances, counts)
    failures = report(declared, notations, instances, counts, text, print, list_all)
    print("names with an unexpected candidate, and captured notations: %d" % failures)
    if self_test:
        planted = dict(declared)
        planted["Set.max"] = [("planted", 0, "def", False)]
        planted["Filter.Finset.card"] = [("planted", 0, "def", False)]
        extra = notations + [("Set", "planted", 0, ["⌊", "⌋₊"], 'notation "⌊" a "⌋₊" => planted a')]
        detected = report(planted, extra, instances, counts, text, lambda *a: None)
        ok = detected == failures + 3
        print("self-test: three planted clashes (Set.max, Filter.Finset.card, a scoped ⌊ ⌋₊): %s"
              % ("detected" if ok else "NOT DETECTED"))
        failures += 0 if ok else 1
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
