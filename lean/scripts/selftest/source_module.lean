-- EXPECT: AuditSelfTestProbe.lean: a `module` header is not on the list of allowed commands
-- EXPECT: read no source: SOURCES FAIL
-- MODE: sources
-- A file that begins with `module` is compiled under other rules for
-- what it sees and exports; no corpus file is one, and the pass must
-- refuse it.
module

theorem Erdos.probeModule : True := trivial
