#!/usr/bin/env bash
# Applies the GitHub metadata that the repository itself cannot hold:
# the profile name/bio/links, and the description, topics and homepage of
# each repository whose settings page was never filled in.
#
# Requires a token that may edit the account profile — a classic PAT with the
# `user` scope, or `gh auth login` as the account owner.
#
#   ./scripts/apply-profile.sh            # apply
#   ./scripts/apply-profile.sh --dry-run  # show the calls, touch nothing
#
# Pinned repositories have no API: the script prints the order to set by hand.

set -euo pipefail

LOGIN="egor-ppetrov"
NAME="Egor Petrov"
BIO="Web & product developer | Landing pages, CRM, Telegram bots and mini apps | ITMO Congress winner 2026"
BLOG="https://egor-ppetrov.github.io/portfolio/"
LOCATION="Russia"

DRY_RUN=0
[[ "${1:-}" == "--dry-run" ]] && DRY_RUN=1

run() {
  if (( DRY_RUN )); then
    printf '  + %s\n' "$*"
  else
    "$@"
  fi
}

# repo|description|topic,topic,topic|homepage (empty homepage = leave as is)
REPOS=(
  "portfolio|Portfolio of Egor Petrov — web developer: landing pages, CRM systems, Telegram bots and mini apps for businesses|portfolio,personal-website,html,css,javascript,github-pages|https://egor-ppetrov.github.io/portfolio/"
  "training|Forma — PWA workout planner with a mini resistance band: exercises, nutrition diary, measurements and reminders|pwa,fitness,workout,html,css,javascript,github-pages|https://egor-ppetrov.github.io/training/"
  "coreline_game_bot|CORELINE — tower-defense game inside Telegram: 6 floors, 30 sectors, 7 defense systems, 5 roles and bosses|telegram,mini-app,telegram-bot,game,tower-defense,javascript,canvas|"
  "vr_165_bot|Telegram bot for a school schedule (grades 5-11): class registration, admin-created events, tomorrow's plan every day at 13:03|telegram,telegram-bot,python,aiogram,sqlite,schedule|"
  "egor-ppetrov|Egor Petrov — web & product developer: projects, stack and languages|github-profile,profile-readme|"
)

echo "Profile"
run gh api -X PATCH user -f "name=$NAME" -f "bio=$BIO" -f "blog=$BLOG" -f "location=$LOCATION" --silent
echo "  name: $NAME"
echo "  bio:  $BIO"
echo "  blog: $BLOG"

echo
echo "Repositories"
for entry in "${REPOS[@]}"; do
  IFS='|' read -r repo desc topics homepage <<<"$entry"
  echo "  $repo"
  if [[ -n "$homepage" ]]; then
    run gh api -X PATCH "repos/$LOGIN/$repo" -f "description=$desc" -f "homepage=$homepage" --silent
  else
    run gh api -X PATCH "repos/$LOGIN/$repo" -f "description=$desc" --silent
  fi

  args=()
  IFS=',' read -ra names <<<"$topics"
  for topic in "${names[@]}"; do
    args+=(-f "names[]=$topic")
  done
  run gh api -X PUT "repos/$LOGIN/$repo/topics" "${args[@]}" --silent
done

echo
echo "Pinned repositories — set by hand at https://github.com/$LOGIN (Customize pins)"
echo "  portfolio, coreline_game_bot, training, vr_165_bot"

if (( ! DRY_RUN )); then
  echo
  echo "Read back:"
  gh api "users/$LOGIN" --jq '"  name: \(.name // "—")\n  bio:  \(.bio // "—")\n  blog: \(.blog // "—")"'
fi
