-- EXPECT: module AuditSelfTestStray: its source is not tracked in the dependency package mathlib at the pinned commit
-- EXPECT: read no source: SOURCES FAIL
-- MODE: sources
-- STRAY: .lake/packages/mathlib/.lake/build/lib/lean
-- The source pass loads the modules outside the corpus that a source
-- names, and a load for use runs initializers. The stray module planted
-- in Mathlib's build folder carries one that prints a worker's closing
-- line and stops the program with status 0, so a worker that loaded it
-- would report this source as read and refused nothing. The pass must
-- judge the module as plain data and refuse it before any worker loads.
import AuditSelfTestStray

theorem Erdos.probeUsesStray : AuditSelfTestStray.value = 0 := rfl
