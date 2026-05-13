#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import re

file_path = r'd:\KEIL5_WORK\AC_FreeRTOS\AC-_FreeRTOSV1.0\CODE\APP\WSFunctionAPP.c'

# Read file
with open(file_path, 'r', encoding='utf-8', errors='replace') as f:
    content = f.read()

# Replace garbled patterns with correct Chinese
replacements = [
    (r'锟较猴拷锟斤拷胜锟斤拷锟斤拷源', '无线通讯协议处理源'),
    (r'全锟街憋拷锟斤拷', '全局变量'),
    (r'锟斤拷锟斤拷锟斤拷锟斤拷', '函数声明'),
    (r'锟斤拷始锟斤拷协', '初始化协议'),
    (r'锟斤拷锟斤拷', ''),  # Remove remaining garbled
]

for pattern, replacement in replacements:
    content = re.sub(pattern, replacement, content)

# Remove any remaining garbled characters
content = re.sub(r'[锟較幄抦腰覨䖍鸧齉鷇龞]', '', content)

# Save file
with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("修复完成！")
