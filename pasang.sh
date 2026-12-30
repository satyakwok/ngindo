#!/bin/sh
set -eu
if [ "$#" -ne 1 ]; then
  echo 'Pemakaian: sh pasang.sh /folder/skills' >&2
  exit 2
fi
case "$1" in
  /*) ;;
  *) echo 'Gunakan path absolut.' >&2; exit 2 ;;
esac
src=$(CDPATH='' cd -P "$(dirname "$0")/skills/ngindo" && pwd)
dest=$1/ngindo
umask 022
mkdir -p "$1"
# mkdir gagal jika tujuan sudah ada, termasuk symlink.
mkdir "$dest" || exit 1
cp -R "$src/gaya" "$src/rujukan" "$src/terjemah" "$src/terjemah.md" "$src/LICENSE" "$dest/"
cp "$src/SKILL.md" "$dest/"
printf 'Terpasang di %s\n' "$dest"
