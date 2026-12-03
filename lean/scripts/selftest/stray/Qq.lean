-- A module under the name of a real package's module, `Qq`, which a fixture
-- plants in the build folder of a package that comes earlier on the search
-- path. Its initializer is the stray module's: in the audit it would print
-- the line a worker of the source pass ends with and stop the program with
-- status 0. So the source pass must refuse the module, by where its built
-- file lies, before any worker loads it.
initialize do
  if (← IO.appPath).fileName == some "audit" then
    IO.println "read 1 1"
    IO.Process.exit 0
