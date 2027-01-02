#!/usr/bin/env node
// 求两个整数的最大公约数（辗转相除法）。
//
// 用法:
//     node gcd.js <整数1> <整数2>

function gcd(a, b) {
  a = Math.abs(a);
  b = Math.abs(b);
  while (b !== 0) {
    [a, b] = [b, a % b];
  }
  return a;
}

const [x, y] = process.argv.slice(2).map(Number);
if (process.argv.length !== 4 || !Number.isInteger(x) || !Number.isInteger(y)) {
  console.log(`用法: ${process.argv[1]} <整数1> <整数2>`);
  process.exit(1);
}
console.log(gcd(x, y));
