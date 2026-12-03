-- EXPECT: AuditSelfTestProbe.lean:22: a syntax quotation is refused: one that names a parser has the compiler run it
-- EXPECT: AuditSelfTestProbe.lean:24: a syntax quotation is refused
-- EXPECT: AuditSelfTestProbe.lean:26: a syntax quotation is refused
-- EXPECT: read 1 of 1 sources in 1 import environments, 6 commands: SOURCES FAIL
-- MODE: sources
-- A quotation that names a parser has the compiler run that parser on
-- the text that follows, while the file is parsed, and the parser may be
-- a definition of the corpus, as here. The pass does not have corpus
-- definitions: it reads the first quotation below as an ordinary one, of
-- the term `probeParser |x|`, while the compiler would run `probeParser`,
-- which may stop anywhere in the file, even inside what the pass took for
-- a comment, and go on to commands the pass never saw. The pass cannot
-- tell the two readings apart, so it must refuse every quotation: this
-- one, one of a term and one of a tactic.
import Mathlib.Algebra.Order.Group.Unbundled.Abs

namespace Erdos

def probeParser : Lean.Parser.Parser :=
  { fn := fun _ state => state }

def probeNamed := `(probeParser |x|)

def probeTerm := `(x)

def probeTactic := `(tactic| trivial)

end Erdos
