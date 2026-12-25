#!/bin/bash
# host.sh slug video thumb title [snippet.mp4 snippet-cover.jpg]
set -e; D=$(mktemp -d); cp "$2" $D/$1.mp4; cp "$3" $D/$1-thumb.jpg; [ -n "$5" ] && cp "$5" $D/$1-snippet.mp4 && cp "$6" $D/$1-snippet.jpg; cd $D; git init -q -b kids/$1; git config user.name Claude; git config user.email noreply@anthropic.com
git add .; git commit -qm "$4 video and thumbnail

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Vp9zBYLCxf3KnwG6UHeQ62"
git remote add origin https://github.com/gsandhu13/g9-vibe-media; git push -q origin kids/$1 2>&1|tail -2
for f in *; do u=https://raw.githubusercontent.com/gsandhu13/g9-vibe-media/kids/$1/$f; echo $u; curl -sIL "$u"|grep -iE "^HTTP|content-(type|length)"; done
