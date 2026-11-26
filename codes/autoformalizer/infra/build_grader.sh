#!/usr/bin/env bash
# Build the AutoformBench grading tools natively at the revisions pinned in
# data/benchmarks/autoformbench/harbor/images/verifier/Dockerfile.
# Output: $AFB_TOOLS/bin/{lean4export,nanoda_bin,landrun,comparator}
set -euo pipefail
AFB_TOOLS=${AFB_TOOLS:-$HOME/tools/autoformbench}
TOOLCHAIN=leanprover/lean4:v4.32.2
mkdir -p "$AFB_TOOLS/bin" && cd "$AFB_TOOLS"

fetch() {  # url dir rev
  [ -d "$2" ] || git clone -q "$1" "$2"
  git -C "$2" checkout -q --detach "$3"
}

fetch https://github.com/leanprover/lean4export.git lean4export 4e7915201d3f9f04470d9eae002fa695f7cdc589
(cd lean4export && elan override set "$TOOLCHAIN" && lake build lean4export)
install -m 0755 lean4export/.lake/build/bin/lean4export bin/

fetch https://github.com/robsimmons/nanoda_lib.git nanoda 68d5ca9db226849b41a6fff59d796ff19d0a8840
(cd nanoda && cargo build --locked --release)
install -m 0755 nanoda/target/release/nanoda_bin bin/

GOBIN="$AFB_TOOLS/bin" GO111MODULE=on go install github.com/zouuup/landrun/cmd/landrun@5ed4a3db3a4ad930d577215c6b9abaa19df7f99f

fetch https://github.com/leanprover/comparator.git comparator 789279735fe44c1c05dc54bb9f46ba4d9b8c7611
(cd comparator && lake build lean4export comparator)
install -m 0755 comparator/.lake/build/bin/comparator bin/
ls -l bin
