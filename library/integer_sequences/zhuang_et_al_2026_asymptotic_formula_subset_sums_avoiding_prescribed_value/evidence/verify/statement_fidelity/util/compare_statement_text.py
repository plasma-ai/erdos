"""Compare the declarations of a challenge statement file with the statement
files of the development it challenges, token by token.

Usage:
    python3 -I compare_statement_text.py [--self-test] <Challenge.lean> <tree>

`<tree>` is the root of an extracted copy of the external tree. The program
reads four Lean files as text and runs nothing from them. Comments and
documentation strings are removed, white space is normalized, and each
declaration is keyed by its full name (enclosing namespace included). For a
definition or an instance the whole declaration is compared; for a theorem in
STATEMENT_ONLY the statement before the top-level `:=` is compared and the proof
text is only reported. The program prints every declaration of the challenge
file with what it matched, the declarations of the development files that have
no counterpart, and each file's import, open and attribute lines. Exit status 0
when every declaration in EXPECTED matches, 1 otherwise. With --self-test it
also changes one token of the challenge text in memory and requires the
comparison to fail.

It compares source text only. It cannot see elaboration: an imported module, an
opened namespace or an instance in scope can change what the same text means.
"""

import re
import sys

DEVELOPMENT_FILES = (
    "E361/Erdos361/W0/Contract.lean",
    "E361/Erdos361/Model/Final/Statement.lean",
    "CoreJia/Erdos361/Main.lean",
)

# Every declaration the challenge file must share with the development.
EXPECTED = (
    "Erdos361.W0Contract.intervalMass",
    "Erdos361.W0Contract.gamma",
    "Erdos361.W0Contract.envelope",
    "Erdos361.Final.AvoidsSubsetSum",
    "Erdos361.Final.«instance (n : ℕ) (A : Finset ℕ) : Decidable (AvoidsSubsetSum n A)»",
    "Erdos361.Final.maxSubsetSumAvoidingCard",
    "Erdos361.Final.subsetSumAvoidanceNumber",
    "Erdos361.Final.fNorm",
    "Erdos361.Final.exists_nondivisor",
    "Erdos361.Final.snd",
    "Erdos361.Final.stair",
    "Erdos361.Final.primeValues",
    "Erdos361.Final.primeEnvelope",
    "Erdos361.Final.mPrime",
    "Erdos361.Final.finalMainTerm",
    "Erdos361.Final.ErrorTendsToZero",
    "Erdos361.Final.Erdos361Asymptotic",
    "Erdos361.Final.erdos361_unconditional",
)
# The challenge file states this theorem without its proof.
STATEMENT_ONLY = {"Erdos361.Final.erdos361_unconditional"}
# Present in the challenge file only; reported here and examined in the review.
CHALLENGE_ONLY = {"Erdos361.Final.finalMainTerm._proof_1"}

START = re.compile(
    r"^(def|theorem|instance|structure|namespace|end|open|attribute|noncomputable section"
    r"|run_cmd|#print|@\[expose\] public section|module|public import|import)\b"
)
CONTEXT = ("public import", "import", "open", "attribute")


def strip_comments(text):
    """Remove `/- ... -/` comments (nested, documentation included) and `--` comments."""
    out, i, depth = [], 0, 0
    while i < len(text):
        two = text[i : i + 2]
        if two == "/-":
            depth += 1
            i += 2
        elif two == "-/" and depth:
            depth -= 1
            i += 2
        elif depth:
            i += 1
        elif two == "--":
            while i < len(text) and text[i] != "\n":
                i += 1
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def parse(text):
    """Return (declarations, context lines) of one file.

    A declaration maps its full name to (kind, statement tokens, body tokens,
    enclosing namespace).
    """
    chunks, current = [], None
    for line in strip_comments(text).splitlines():
        if START.match(line):
            current = [line]
            chunks.append(current)
        elif current is not None and line.strip():
            current.append(line)
    found, context, namespace = {}, [], []
    for chunk in chunks:
        tokens = " ".join(chunk).split()
        kind = tokens[0]
        if " ".join(chunk).startswith(CONTEXT):
            context.append(" ".join(tokens))
        if kind == "namespace":
            namespace.append(tokens[1])
        elif kind == "end" and len(tokens) > 1 and namespace and namespace[-1] == tokens[1]:
            namespace.pop()
        elif kind in ("def", "theorem", "instance", "structure"):
            cut = tokens.index(":=") if ":=" in tokens else len(tokens)
            statement, body = tokens[:cut], tokens[cut:]
            name = "«" + " ".join(statement) + "»" if kind == "instance" else tokens[1]
            prefix = ".".join(namespace)
            qualified = not prefix or name.startswith("Erdos361.")
            found[name if qualified else prefix + "." + name] = (kind, statement, body, prefix)
    return found, context


def qualify(statement, prefix, names):
    """Statement tokens with each bare name that `prefix` declares written in full."""
    return [prefix + "." + t if prefix and prefix + "." + t in names else t for t in statement]


def compare(challenge_text, development_texts, quiet=False):
    say = (lambda *args: None) if quiet else print
    challenge, challenge_context = parse(challenge_text)
    development, contexts = {}, {"Challenge.lean": challenge_context}
    for rel, text in development_texts.items():
        declarations, contexts[rel] = parse(text)
        for name, value in declarations.items():
            development[name] = value + (rel,)
    names = set(challenge) | set(development)
    failures = 0
    for name, (kind, statement, body, prefix) in challenge.items():
        if name in CHALLENGE_ONLY:
            say(f"ONLY IN CHALLENGE  {name}: {' '.join(statement)}")
            continue
        if name not in EXPECTED or name not in development:
            say(f"UNMATCHED          {name}")
            failures += 1
            continue
        d_kind, d_statement, d_body, d_prefix, rel = development[name]
        same_statement = kind == d_kind and qualify(statement, prefix, names) == qualify(
            d_statement, d_prefix, names
        )
        same_body = body == d_body
        if name in STATEMENT_ONLY:
            ok = same_statement
            note = f"  (proof text {'same' if same_body else 'differs'})"
            say(f"{'SAME STATEMENT' if ok else 'DIFFERENT':18} {name}  <-  {rel}{note}")
        else:
            ok = same_statement and same_body
            say(f"{'SAME TEXT' if ok else 'DIFFERENT':18} {name}  <-  {rel}")
        failures += 0 if ok else 1
    for name in EXPECTED:
        if name not in challenge:
            say(f"MISSING            {name}")
            failures += 1
    say("development declarations with no counterpart in the challenge file:")
    for name in sorted(name for name in development if name not in challenge):
        say(f"                   {name}  ({development[name][4]})")
    say("import, open and attribute lines:")
    for rel, lines in contexts.items():
        for line in lines:
            say(f"                   {rel}: {line}")
    return failures


def main(argv):
    self_test = "--self-test" in argv
    args = [a for a in argv if a != "--self-test"]
    if len(args) != 2:
        print(__doc__)
        return 2
    with open(args[0], encoding="utf-8") as handle:
        challenge_text = handle.read()
    development_texts = {}
    for rel in DEVELOPMENT_FILES:
        with open(args[1].rstrip("/") + "/" + rel, encoding="utf-8") as handle:
            development_texts[rel] = handle.read()
    failures = compare(challenge_text, development_texts)
    print(f"declarations that differ or are unmatched: {failures}")
    if self_test:
        mutated = challenge_text.replace("Finset.range (p - 1)", "Finset.range p")
        if mutated == challenge_text:
            print("self-test: the token to change was not found")
            return 1
        detected = compare(mutated, development_texts, quiet=True)
        verdict = "detected" if detected == 1 else "NOT DETECTED"
        print(f"self-test: one token of `stair` changed in memory: {verdict}")
        failures += 0 if detected == 1 else 1
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
