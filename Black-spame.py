#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import time
import itertools
import re
import requests
import os
from colorama import Fore, Style, init

init()

#=========================================
#          زخرفة + أنيميشن
#=========================================

def anime_text(text, delay=0.03):
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(delay)
    print()

def banner():
    os.system("clear")
    print(Fore.RED)
    anime_text("██████╗ ██╗      █████╗  ██████╗██╗  ██╗", 0.002)
    anime_text("██╔══██╗██║     ██╔══██╗██╔════╝██║ ██╔╝", 0.002)
    anime_text("██████╔╝██║     ███████║██║     █████╔╝ ", 0.002)
    anime_text("██╔══██╗██║     ██╔══██║██║     ██╔═██╗ ", 0.002)
    anime_text("██████╔╝███████╗██║  ██║╚██████╗██║  ██╗", 0.002)
    anime_text("╚═════╝ ╚══════╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝", 0.002)
    print(Style.RESET_ALL)
    anime_text(Fore.LIGHTRED_EX + "            ✦ BLACK TOOL ✦" + Style.RESET_ALL, 0.05)
    print()

def clean(s):
    return re.sub(r"[\u00A0\x00-\x1F\x7F-\x9F]", " ", s).strip()


#=========================================
#           واجهة إدخال البيانات
#=========================================

banner()
anime_text(Fore.LIGHTGREEN_EX + "[+] أدخل البيانات المطلوبة ↓" + Style.RESET_ALL, 0.02)

TOKEN = input(Fore.LIGHTBLUE_EX + "\n[•] أدخل التوكن: " + Style.RESET_ALL)
CHANNEL = input(Fore.LIGHTBLUE_EX + "[•] أدخل ايدي القروب: " + Style.RESET_ALL)

count = int(input(Fore.LIGHTBLUE_EX + "\n[•] كم اسم تريد تغييره بالتناوب؟ " + Style.RESET_ALL))

NAMES = []
for i in range(count):
    name = input(Fore.LIGHTGREEN_EX + f"[+] أدخل الاسم رقم {i+1}: " + Style.RESET_ALL)
    NAMES.append(name)

DELAY = 0  # يمكنك تغييره إذا تحتاج


#=========================================
#             API Setup
#=========================================

url = f"https://discord.com/api/v9/channels/{CHANNEL}"
hdr = {"Authorization": TOKEN, "Content-Type": "application/json"}

print("\n" + Fore.LIGHTRED_EX + "[*] بدء تغيير الأسماء — استخدم Ctrl+C للإيقاف" + Style.RESET_ALL)
time.sleep(1)

#=========================================
#          بدء التغيير المستمر
#=========================================

try:
    for nm in itertools.cycle(NAMES):

        nm = clean(nm)

        try:
            r = requests.patch(url, headers=hdr, json={"name": nm}, timeout=10)
        except Exception as e:
            print(Fore.LIGHTBLUE_EX + "[!] خطأ شبكي:" + Style.RESET_ALL, e)
            time.sleep(DELAY)
            continue

        if r.status_code == 200:
            anime_text(Fore.LIGHTGREEN_EX + "[+] تم التغيير إلى: " + Style.RESET_ALL + nm, 0.03)
        else:
            print(Fore.RED + f"[!] خطأ HTTP: {r.status_code}" + Style.RESET_ALL)

        time.sleep(DELAY)

except KeyboardInterrupt:
    print("\n[*] تم الإيقاف بنجاح.")
