#!/usr/bin/env bash
# Stage 8 (hammer-contact-correction-plan.md, A7): one generation's keyboard strike runs, every chunk under the three
# grade-boundary pairs, side by side. Resumable: a finished output is kept and skipped; an unfinished run saves after
# every note and picks up from there (its checkpoint sits beside the output and is removed when the run ends); and
# each run writes its output to a temporary name first, so a partial file is never taken for a finished one.
#
# Usage, from the repository root:
#     tools/stage8_strikes.sh PREFIX FIRST_SEED SURVEY.json
# PREFIX is the generation's prefix as `hammer_contact_smc.py prior` or `propose` wrote it (PREFIX_c{i}.inst.json);
# chunk i is struck with seed FIRST_SEED + i, one seed for its three runs.
set -euo pipefail
prefix=$1
first_seed=$2
survey=$3
# The stage-6 note list (plan §5n), unchanged.
notes=33,36,39,42,45,47,48,50,59,60,65,67,69,71,72,74,76,77,79,81,83,84,86,88,90,96
# Struck for their contact times alone: each grade's end notes under the three boundary pairs that the list lacks.
contact_notes=53,73,75
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
pids=()
i=0
while [ -e "${prefix}_c${i}.inst.json" ]; do
    for split in blank-pickup code damper-felt; do
        out="${prefix}_c${i}_${split}.json"
        if [ -s "$out" ]; then
            echo "kept $out"
            continue
        fi
        (
            python3 -I tools/hammer_contact.py keyboard3b --origin fillet-floor --split "$split" \
                --seed $((first_seed + i)) --survey "$survey" --notes "$notes" \
                --instruments "${prefix}_c${i}.inst.json" --pp-contact --contact-notes "$contact_notes" \
                --checkpoint "$out.checkpoint" --out "$out.part" >> "${prefix}_c${i}_${split}.log" 2>&1
            mv "$out.part" "$out"
            rm -f "$out.checkpoint"
        ) &
        pids+=($!)
    done
    i=$((i + 1))
done
status=0
for pid in "${pids[@]}"; do
    wait "$pid" || status=1
done
echo "strike runs finished with status $status"
exit $status
