#!/bin/sh
# Stop hook: blocks once (exit 2) if the session leaves loose ends. See CLAUDE.md.
input=$(cat | tr '\n' ' ')
# Never block twice in a row: that could loop forever.
printf '%s' "$input" | grep -Eq '"stop_hook_active" *: *true' && exit 0
top=$(git rev-parse --show-toplevel 2>/dev/null) || exit 0
cd "$top" || exit 0
[ -f TASKS.md ] || exit 0
me=$(printf '%s' "$input" | sed -n 's/.*"session_id" *: *"\([^"]*\)".*/\1/p')

problems=""
add() { problems="$problems- $1
"; }

mine=0    # I still hold a claim
shared=0  # another live session works in this checkout
live=" "  # slugs with a live claim of another session
for ref in $(git for-each-ref --format='%(refname)' refs/claims); do
    slug=${ref#refs/claims/}
    read -r pid session dir <<EOF
$(git cat-file -p "$ref")
EOF
    if [ -n "$me" ] && [ "$session" = "$me" ]; then
        mine=1
        add "you still hold the claim on '$slug': finish it (CLAUDE.md section 4), or leave it [~] with notes/$slug.md committed; then release the claim."
    elif ps -p "$pid" -o args= 2>/dev/null | grep -q claude; then
        live="$live$slug "
        [ "$dir" = "$top" ] && shared=1
    fi
done

# With another live session here, the files are in flux and not ours to judge.
if [ "$shared" = 0 ]; then
    dirty=$(git status --porcelain)
    [ -n "$dirty" ] && add "uncommitted changes; commit those of your task by name, leave any that are not yours:
$dirty"

    for slug in $(sed -n 's/^## \[~\] *\([^ ]*\).*/\1/p' TASKS.md); do
        case "$live" in *" $slug "*) continue ;; esac
        [ -f "notes/$slug.md" ] ||
            add "'$slug' is [~] without a note: if you worked on it, finish it or write notes/$slug.md; otherwise leave it."
    done

    if [ -d tests ]; then
        out=$(python3 -B -m unittest discover -s tests 2>&1)
        rc=$?
        # Exit 5 means no tests were found (Python 3.12+).
        if [ "$rc" -ne 0 ] && [ "$rc" -ne 5 ]; then
            names=$(printf '%s\n' "$out" | sed -n 's/^\(FAIL\|ERROR\): \([^ ]*\).*/\2/p' | sort -u)
            [ -n "$names" ] || names="(the test run itself)"
            unknown=$(printf '%s\n' "$names" | while IFS= read -r n; do
                cat notes/*.md 2>/dev/null | grep -Fqw -e "$n" || printf '%s; ' "$n"
            done)
            [ -n "$unknown" ] && add "red tests: $unknown fix them if your work broke them. If they are outside your task, do NOT touch them: record the names in notes/<slug>.md, commit that, and report them."
        fi
    fi
fi

[ -z "$problems" ] && exit 0
printf 'Before stopping:\n%s' "$problems" >&2
exit 2
