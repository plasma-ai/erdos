#!/usr/bin/env bash
set -euo pipefail

# Restore the toolchain and thread limit in each Comparator sandbox
# ----------------------------------------------------------------
# Usage: bwrap.sh BWRAP_ARGS... -- TOOL ARGS...
# Lake starts this wrapper with env -i. It supplies the absolute tool
# path after -- and binds the same toolchain inside the sandbox.
args=()
search=/usr/local/bin:/usr/bin:/bin
while [[ $# -gt 0 ]]; do
    if [[ $1 == --setenv && $2 == PATH ]]; then
        search=$3
    elif [[ $1 == -- ]]; then
        case $2 in
            /*/bin/lake | /*/bin/leanexport | /*/bin/leanchecker)
                prefix=${2%/bin/*}
                test -x "$prefix/bin/lean"
                exec /usr/bin/bwrap "${args[@]}" \
                    --setenv LEAN_NUM_THREADS 4 --setenv LEAN_SYSROOT "$prefix" \
                    --setenv PATH "$prefix/bin:$search" "$@"
                ;;
            *) echo "Unexpected Comparator program" >&2 && exit 1 ;;
        esac
    fi
    args+=("$1")
    shift
done
echo "Missing bubblewrap command separator." >&2
exit 1
