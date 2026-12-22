unsafe def main : IO Unit := do
  initSearchPath (← findSysroot)
  let env ← importModules #[{ module := `Mathlib }] {} (trustLevel := 0)
  let roots := env.constants.fold (fun (ns : Array Name) n _ =>
    if privateToUserName n == `List.map_id then ns.push n else ns)
    #[`Quot, `Quot.mk, `Quot.lift, `Quot.ind]
  unless roots.size ≥ 6 do throw <| IO.userError "Expected colliding List.map_id names"
  let closure ← dependencyClosure env roots
  let empty ← mkEmptyEnvironment
  discard <| replayBatches env closure empty `Probe
  IO.println "Quotient and private-name probe succeeded"
