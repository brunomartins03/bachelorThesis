import Mathlib

open Lean in
#eval show CoreM Unit from do
  let env ← getEnv
  let names := env.constants.fold (init := #[]) fun acc n _ =>
    if n.isInternal then acc else acc.push n.toString
  IO.FS.writeFile "/opt/mathlib_names.txt" ("\n".intercalate (names.qsort (· < ·)).toList)
