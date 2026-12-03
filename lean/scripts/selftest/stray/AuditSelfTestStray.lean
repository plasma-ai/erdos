-- The module that a fixture with a `-- STRAY:` line plants among the built
-- modules, where no library owns it. Its initializer runs in any program
-- that loads the module for use. In the audit it would print the line a
-- worker of the source pass ends with and stop the program with status 0:
-- an audit that loaded it would pass in silence, and a worker that loaded
-- it would report that it had read its sources. So the audit and the
-- source pass must refuse the module before they load anything.
initialize do
  if (← IO.appPath).fileName == some "audit" then
    IO.println "read 1 1"
    IO.Process.exit 0

def AuditSelfTestStray.value : Nat := 0
