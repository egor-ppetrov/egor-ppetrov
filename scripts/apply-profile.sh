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
NAME="Егор Петров"
BIO="Веб- и продуктовый разработчик | Лендинги, CRM, Telegram-боты и мини-приложения | Победитель ИТМО-2026"
BLOG="https://egor-ppetrov.github.io/portfolio/"
LOCATION="Россия"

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
  "portfolio|Сайт-портфолио Егора Петрова: лендинги, CRM, Telegram-боты и мини-приложения для бизнеса|portfolio,personal-website,html,css,javascript,github-pages|https://egor-ppetrov.github.io/portfolio/"
  "training|«Форма» — PWA-план домашних тренировок с мини-резинкой: техника, дневник питания, замеры и напоминания|pwa,fitness,workout,html,css,javascript,github-pages|https://egor-ppetrov.github.io/training/"
  "coreline_game_bot|CORELINE — tower-defense в Telegram: 6 этажей, 30 секторов, 7 систем обороны, 5 ролей и боссы|telegram,mini-app,telegram-bot,game,tower-defense,javascript,canvas|"
  "vr_165_bot|Telegram-бот расписания для классов 5–9: регистрация по классу, события от админа, план на завтра|telegram,telegram-bot,python,aiogram,sqlite,schedule|"
  "egor-ppetrov|Профиль Егора Петрова: проекты, стек и статистика|github-profile,profile-readme|"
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
