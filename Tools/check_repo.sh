#!/bin/sh
# Sanity check before committing/pushing the UE5 project.
# Run from anywhere inside the repo:  sh Tools/check_repo.sh

cd "$(git rev-parse --show-toplevel)" || exit 1

# Files that would be committed: tracked + new, minus ignored.
files=$(git ls-files --cached --others --exclude-standard)
count=$(printf '%s\n' "$files" | grep -c .)
echo "Files git will track: $count (assignment expects ~600 after the UE project is added)"

problems=0

generated=$(printf '%s\n' "$files" | grep -E '(^|/)(Binaries|Saved|Intermediate|DerivedDataCache)/')
if [ -n "$generated" ]; then
    printf "\n%s\n" "! Generated UE folders are tracked - remove them with: git rm -r --cached <folder>"
    printf '%s\n' "$generated" | head -10
    problems=1
fi

big=$(printf '%s\n' "$files" | while IFS= read -r f; do
    [ -f "$f" ] && size=$(wc -c < "$f") && [ "$size" -gt 50000000 ] && echo "$((size / 1000000)) MB  $f"
done)
if [ -n "$big" ]; then
    printf "\n%s\n" "! Files over 50 MB (GitHub rejects anything over 100 MB):"
    printf '%s\n' "$big"
    problems=1
fi

uprojects=$(printf '%s\n' "$files" | grep '\.uproject$')
[ -n "$uprojects" ] && printf "\n%s\n" "UE project: $uprojects"

[ "$problems" -eq 0 ] && printf "\n%s\n" "OK - nothing suspicious."
exit $problems
