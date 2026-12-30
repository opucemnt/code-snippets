#!/usr/bin/env bash
# 把文本编码成摩尔斯电码（字母间空格，单词间 /）。
# 用法: ./morse.sh SOS
if [ $# -eq 0 ]; then
  echo "用法: morse.sh <文本...>"
  exit 1
fi
text=$(printf '%s' "$*" | tr 'a-z' 'A-Z')
out=""
for ((i = 0; i < ${#text}; i++)); do
  ch=${text:i:1}
  case "$ch" in
    A) code=".-";; B) code="-...";; C) code="-.-.";; D) code="-..";;
    E) code=".";; F) code="..-.";; G) code="--.";; H) code="....";;
    I) code="..";; J) code=".---";; K) code="-.-";; L) code=".-..";;
    M) code="--";; N) code="-.";; O) code="---";; P) code=".--.";;
    Q) code="--.-";; R) code=".-.";; S) code="...";; T) code="-";;
    U) code="..-";; V) code="...-";; W) code=".--";; X) code="-..-";;
    Y) code="-.--";; Z) code="--..";;
    0) code="-----";; 1) code=".----";; 2) code="..---";; 3) code="...--";;
    4) code="....-";; 5) code=".....";; 6) code="-....";; 7) code="--...";;
    8) code="---..";; 9) code="----.";;
    ' ') code="/";;
    *) continue;;
  esac
  if [ -z "$out" ]; then out="$code"; else out="$out $code"; fi
done
echo "$out"
