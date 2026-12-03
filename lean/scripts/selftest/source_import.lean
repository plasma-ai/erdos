-- EXPECT: module Audit.Sources: a corpus module imports a module outside the corpus, the toolchain and the dependency packages
-- EXPECT: read no source: SOURCES FAIL
-- MODE: sources
-- The pass loads the modules outside the corpus that a source names, and
-- loading a module runs its initializers. A module that the audit's
-- check 0 would refuse after a build must be refused here before
-- anything loads it; the audit library stands for one.
import Audit.Sources

theorem Erdos.probeImports : True := trivial
