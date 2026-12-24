#!/bin/sh
# Look for keys in every version of every file, not only today's files.
found=$(git log -p --all -- . ':!check_secrets.sh' | grep -nE '^\+.*(sk-ant-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|BEGIN [A-Z ]*PRIVATE KEY)')
[ -z "$found" ] && echo "No keys found in the Git history." && exit 0
echo "$found"; echo "Keys found. Replace the key first, then clean the history."; exit 1
