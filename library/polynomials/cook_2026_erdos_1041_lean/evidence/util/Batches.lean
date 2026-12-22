/-!
# Replay under Lean 4.29.1

The kernel distinguishes full names. The elaborator's AsyncConsts index
also stores private names with the module prefix stripped. Keep the
kernel environment across batches, but start each call to the stock
replayer with a fresh elaborator index. The source environment supplies
dependency edges only. Every entry is checked from the empty kernel.
-/

private abbrev ReplayMap := Std.HashMap Name ConstantInfo

private def collision (batch : ReplayMap) : Option (Name × Name) := Id.run do
  let mut origins : Std.HashMap Name Name := {}
  for (n, ci) in batch.toList do
    -- Each quotient entry makes the stock replayer add the whole block.
    let key := if ci matches .quotInfo _ then `Quot else privateToUserName n
    if let some other := origins[key]? then return some (other, n)
    origins := origins.insert key n
  return none

private def partitionReplay (batch deps : ReplayMap) : IO (ReplayMap × ReplayMap) := do
  let mut prereqs : ReplayMap := {}
  let mut rest : ReplayMap := {}
  for (n, ci) in batch.toList do
    -- The stock replay call checks each postponed constructor and recursor
    -- against the names generated in that call. Dependency traversal already
    -- includes the constructors of an inductive, but not all its recursors.
    let included := match ci with
      | .recInfo value => value.all.any (fun owner => deps.contains owner)
      | .ctorInfo value => deps.contains value.induct
      | _ => deps.contains n
    if included then
      prereqs := prereqs.insert n ci
    else
      rest := rest.insert n ci
  unless prereqs.size != 0 && rest.size != 0 && prereqs.size + rest.size == batch.size do
    throw <| IO.userError "Dependency split did not partition the batch"
  return (prereqs, rest)

private def replayBatches (source : Environment) (closure : ReplayMap)
    (empty : Environment) (target : Name) : IO Kernel.Environment := do
  let mut kernel := empty.toKernelEnv
  let mut pending := #[closure]
  let mut covered : NameSet := {}
  let mut calls := 0
  if closure.contains `Quot then
    unless closure.contains `Eq do
      throw <| IO.userError "Quotient replay requires Eq"
    let eqDeps ← dependencyClosure source #[`Eq]
    let (prereqs, rest) ← partitionReplay closure eqDeps
    pending := #[rest, prereqs]
  while !pending.isEmpty do
    let batch := pending.back!
    pending := pending.pop
    if let some (x, y) := collision batch then
      let deps ← dependencyClosure source #[x]
      let deps ← if deps.contains y then dependencyClosure source #[y] else pure deps
      let (prereqs, rest) ← partitionReplay batch deps
      unless prereqs.contains x != prereqs.contains y do
        throw <| IO.userError s!"Cannot separate {x} from {y}"
      pending := (pending.push rest).push prereqs
    else
      for (n, ci) in batch.toList do
        if covered.contains n || ci.isUnsafe || ci.isPartial then
          throw <| IO.userError s!"Repeated or unchecked declaration {n}"
        match ci with
        | .recInfo value =>
          unless value.all.all (fun owner => batch.contains owner) do
            throw <| IO.userError s!"Recursor separated from its family: {n}"
        | .ctorInfo value =>
          unless batch.contains value.induct do
            throw <| IO.userError s!"Constructor separated from its family: {n}"
        | .inductInfo value =>
          unless (value.all ++ value.ctors).all (fun member => batch.contains member) do
            throw <| IO.userError s!"Incomplete inductive block: {n}"
        | _ => pure ()
        covered := covered.insert n
      let current := Environment.ofKernelEnv kernel
      let stepEnv ← Environment.replay batch current
      kernel := stepEnv.toKernelEnv
      calls := calls + 1
  for (n, ci) in closure.toList do
    unless covered.contains n do
      throw <| IO.userError s!"Omitted declaration {n}"
    let some got := kernel.find? n | throw <| IO.userError s!"Missing replayed declaration {n}"
    unless got.type == ci.type && got.levelParams == ci.levelParams do
      throw <| IO.userError s!"Replayed declaration differs for {n}"
  IO.eprintln s!"Batch coverage {target} {closure.size} in {calls} calls"
  return kernel
