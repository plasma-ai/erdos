"""Specialize only the shared reader's call site for the Lean 4.29.1 API."""

import sys
from pathlib import Path

here = Path(__file__).resolve().parent
reader = Path(sys.argv[1]).read_text()
mode = sys.argv[2]
marker = "def kindOf : ConstantInfo"
call = "let replayed ← empty.toKernelEnv.replay closure"
if reader.count(marker) != 1 or reader.count(call) != 1:
    raise SystemExit("Unexpected replay source")
header, end = reader.split(marker)
extra = (here / "Batches.lean").read_text() + "\n"
if mode == "reader":
    body = (
        header
        + extra
        + marker
        + end.replace(
            call, "let replayed ← replayBatches solutionEnv closure empty target"
        )
    )
elif mode == "probe":
    body = header + extra + (here / "Probe.lean").read_text()
else:
    raise SystemExit("Expected reader or probe")
sys.stdout.write(body)
