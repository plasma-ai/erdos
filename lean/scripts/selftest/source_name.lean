-- EXPECT: a name it declares or opens holds a tab or a line break
-- EXPECT: read 1 of 1 sources in 1 import environments, 3 commands: SOURCES FAIL
-- MODE: sources
-- The pass tells an `open` that a corpus namespace may turn elsewhere by
-- the names the sources declare, and each source reports its names on
-- one line. A name between `«` and `»` may hold a line break, which would
-- cut that line and lose the names after it; the pass must refuse the
-- source instead.
import Mathlib.Tactic.Common

namespace Erdos

theorem Nat.«probe
broken» : True := trivial

end Erdos
