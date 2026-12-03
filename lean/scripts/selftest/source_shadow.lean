-- EXPECT: module Qq: its source is not tracked in the dependency package batteries at the pinned commit
-- EXPECT: read no source: SOURCES FAIL
-- MODE: sources
-- STRAY: .lake/packages/batteries/.lake/build/lib/lean Qq
-- `Qq` is a real module of the package Qq. The module planted here has its
-- name and stands in the build folder of Batteries, which comes before Qq's
-- on the search path, so every program reads it in place of the real one.
-- It carries the initializer that prints a worker's closing line and stops
-- the program with status 0. The pass must judge the module as plain data,
-- find it in a folder whose package does not track its source, and refuse it
-- before any worker loads it.
import Qq

theorem Erdos.probeNamesQq : True := trivial
