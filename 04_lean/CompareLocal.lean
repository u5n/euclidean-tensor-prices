module

import Lake.Check.Compare
import Lake.Check.Axioms

/-!
Use the comparison and axiom routines bundled with Lake 4.36 on two existing
exports. This local driver provides no isolation or registry attestation.
-/

private def loadExport (path : String) : IO LeanExport.ExportedEnv := do
  LeanExport.parseStream <| .ofHandle (← IO.FS.Handle.mk path .read)

public def main (args : List String) : IO Unit := do
  let ch ← loadExport "Challenge.ndjson"
  let sol ← loadExport "Solution.ndjson"
  let allowed := #[``propext, ``Quot.sound, ``Classical.choice]
  let primitives := #[``Nat.add, ``Nat.sub, ``Nat.mul, ``Nat.pow, ``Nat.gcd, ``Nat.div,
    ``Nat.mod, ``Nat.beq, ``Nat.ble, ``Nat.land, ``Nat.lor, ``Nat.xor, ``Nat.shiftLeft,
    ``Nat.shiftRight, ``String.ofList, ``Char.ofNat, ``List, ``eagerReduce, ``Nat,
    ``String, ``String.mk, ``Char, ``optParam, ``autoParam, ``semiOutParam, ``outParam]
  let names := args.toArray.map String.toName
  if names.isEmpty then throw <| IO.userError "Missing targets"
  IO.ofExcept <| Lake.Check.compareAt ch sol (names ++ allowed) #[] primitives
  for env in #[ch, sol] do
    IO.ofExcept <| Lake.Check.checkAxioms env names #[] allowed
  IO.println s!"Lake.Check.compareAt passed for {names.size} targets and the kernel primitives."
  IO.println "Lake.Check.checkAxioms passed on both proof closures."
