#!/bin/sh
set -eu
helper=$(realpath "$1")
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp "$helper" "$work/helper"
helper="$work/helper"
cd "$work"
unset DISPLAY
app=HLA-NoVR-Launcher-Linux
printf 'original' > "$app"
status=0
timeout 3 "$helper" update || status=$?
test "$status" -eq 1
test "$(cat "$app")" = original
touch "$app.update"
status=0
timeout 3 "$helper" update || status=$?
test "$status" -eq 1
test "$(cat "$app")" = original
printf 'invalid executable' > "$app.update"
status=0
timeout 3 "$helper" update || status=$?
test "$status" -eq 1
test "$(cat "$app")" = original || { echo INVALID_REPLACED_LAUNCHER; exit 1; }
test ! -e "$app.rollback"
printf 'preserve' > "$app.rollback"
printf 'replacement' > "$app.update"
status=0
timeout 3 "$helper" update || status=$?
test "$status" -eq 1
test "$(cat "$app.rollback")" = preserve
test "$(cat "$app")" = original
rm "$app.rollback"
printf '#!/bin/sh\necho launched > marker\n' > "$app.update"
(cd / && timeout 3 "$helper" update)
for i in 1 2 3 4 5; do
    test -s marker && break
    sleep 0.1
done
test ! -e "$app.rollback"
test "$(cat marker)" = launched
test ! -e "$app.update"
