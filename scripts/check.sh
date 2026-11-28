#!/usr/bin/env bash
# learning-notes のルール検証。違反があれば非0で終了する。
set -u
cd "$(dirname "$0")/.."
errors=0
fail() { echo "NG: $*"; errors=$((errors + 1)); }

[ -f index.html ] || fail "index.html がありません"

for dir in topics/*/; do
  [ -d "$dir" ] || continue
  slug=$(basename "$dir")

  [[ "$slug" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]] || fail "$dir: フォルダ名は小文字・数字・ハイフンのみ"
  [ -f "$dir/index.html" ] || fail "$dir: index.html がありません"
  if [ -f "$dir/README.md" ]; then
    grep -q "タグ" "$dir/README.md"   || fail "$dir/README.md: タグがありません"
    grep -q "作成日" "$dir/README.md" || fail "$dir/README.md: 作成日がありません"
  else
    fail "$dir: README.md がありません"
  fi
  grep -q "href=\"topics/$slug/\"" index.html || fail "index.html に topics/$slug/ へのリンクがありません"
done

while IFS= read -r f; do
  grep -qi '<html[^>]*lang=' "$f"        || fail "$f: <html lang> がありません"
  grep -qi 'name="viewport"' "$f"        || fail "$f: viewport メタがありません"
  grep -qEi '(src|srcset)=["'"'"']?(https?:)?//' "$f"            && fail "$f: 外部 src 参照があります"
  grep -qEi '<link[^>]*href=["'"'"']?(https?:)?//' "$f"           && fail "$f: 外部 <link> 参照があります"
  grep -qEi '@import|url\(["'"'"']?(https?:)?//' "$f"             && fail "$f: 外部 CSS 参照があります"
done < <(find index.html topics -name '*.html' 2>/dev/null)

# デザイン（テーマ）の同期と、色・角丸の直書きの検査
if ! theme_out=$(python3 scripts/theme.py check 2>&1); then
  echo "$theme_out"
  errors=$((errors + 1))
fi

if grep -rEn 'AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{30,}|sk-[A-Za-z0-9]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|(api[_-]?key|secret|token|password)["'"'"' ]*[:=]["'"'"' ]*[A-Za-z0-9_\-]{16,}' \
     --include='*.html' --include='*.md' --include='*.yml' --include='*.sh' . --exclude-dir=.git --exclude=check.sh; then
  fail "秘密情報らしき文字列があります"
fi

if [ "$errors" -eq 0 ]; then echo "OK: すべてのチェックに合格"; else echo "$errors 件のエラー"; exit 1; fi
