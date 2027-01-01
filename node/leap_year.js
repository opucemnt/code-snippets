#!/usr/bin/env node
// 判断某年是不是闰年。
//
// 用法:
//     node leap_year.js <年份>

function isLeap(year) {
  return year % 4 === 0 && (year % 100 !== 0 || year % 400 === 0);
}

const arg = process.argv[2];
if (arg === undefined) {
  console.log(`用法: ${process.argv[1]} <年份>`);
  process.exit(1);
}
const year = Number(arg);
if (!Number.isInteger(year)) {
  console.log("请输入一个年份");
  process.exit(1);
}
console.log(isLeap(year) ? `${year} 是闰年` : `${year} 不是闰年`);
