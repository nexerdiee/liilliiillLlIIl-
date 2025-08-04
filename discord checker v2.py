import os
import sys
import time
import random
import string
import requests
import threading
import json
from colorama import init, Fore

init(autoreset=True)

# ===== إعداد شاشة الكونسول =====
os.system("mode con: cols=150 lines=40")
os.system('cls' if os.name == 'nt' else 'clear')
os.system("color 0F")


# ======== إعدادات ========
required_files = ["config.json", "proxies.txt"]
for f in required_files:
    if not os.path.exists(f):
        print(f"[!] Required file '{f}' not found.")
        exit()

with open("config.json", "r") as f:
    config = json.load(f)

WEBHOOK_URL = config.get("webhook_url")
WEBHOOK_NAME = config.get("webhook_name")
WEBHOOK_AVATAR_URL = config.get("webhook_avatar_url")
THREADS = config.get("Thread", 10)

with open("proxies.txt", "r") as f:
    proxies = [line.strip() for line in f if line.strip()]

session = requests.Session()

# ======== إحصائيات ========
class Stats:
    checked = 0
    taken = 0
    sniped = 0

def print_stats():
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        print(f"                                             Checked: {Stats.taken + Stats.sniped} | Taken: {Stats.taken} | Sniped: {Stats.sniped}", end="")
        time.sleep(1)

        

show_stats = True

# ======== أنماط الصيد ========
def mode1():  # شبه ثلاثي مكرر
    characters = string.ascii_lowercase + string.digits + "._"
    repeated_char = random.choice(string.ascii_lowercase + string.digits)
    random_char = random.choice(string.ascii_lowercase + string.digits)
    symbol = random.choice(["_", "."])
    username = [repeated_char, repeated_char, symbol, random_char]
    random.shuffle(username)
    return ''.join(username)

def mode2():  # شية ثلاثي
    chars = string.ascii_lowercase + string.digits
    special = ['_', '.']
    while True:
        letters = random.sample(chars, 2)
        symbols = random.sample(special, 2)
        combo = letters + symbols
        random.shuffle(combo)
        result = ''.join(combo)
        if '..' not in result:
            return result

def mode3():  # رباعي ارقام
    return ''.join(random.choices(string.digits, k=4))

def mode4():  # شبه ثلاثي أرقام + رمز
    digits = string.digits
    special = ['_', '.']
    combo = random.sample(digits, 3)
    combo.append(random.choice(special))
    random.shuffle(combo)
    return ''.join(combo)

def mode5():  # لست
    chars = string.ascii_lowercase + string.digits
    pattern = random.choice(["2x2", "3x1"])
    if pattern == "2x2":
        a, b = random.sample(chars, 2)
        combo = [a, a, b, b]
    else:
        repeated = random.choice(chars)
        other = random.choice([c for c in chars if c != repeated])
        combo = [repeated] * 3 + [other]
    random.shuffle(combo)
    return ''.join(combo)

def mode6():  # شبة ثلاثي عادي + مكرر
    letters = "abcdefghijklmnopqrstuvwxyz"
    numbers = "0123456789"
    patterns = [
        lambda: random.choice(letters) + "_" + random.choice(letters) + random.choice(letters),
        lambda: random.choice(numbers) + "." + random.choice(letters) + random.choice(letters),
        lambda: "." + random.choice(letters) + random.choice(letters) + random.choice(letters)
    ]
    pattern = random.choice(patterns)
    return pattern()

def mode7():  # شبة ثنائي (.)
    chars = string.ascii_lowercase + string.digits
    special = ['.', '.']
    while True:
        letters = random.sample(chars, 2)
        symbols = random.sample(special, 2)
        combo = letters + symbols
        random.shuffle(combo)
        result = ''.join(combo)
        if '..' not in result:
            return result

def mode8():  # شبة ثنائي (_)
    chars = string.ascii_lowercase + string.digits
    special = ['_', '_']
    while True:
        letters = random.sample(chars, 2)
        symbols = random.sample(special, 2)
        combo = letters + symbols
        random.shuffle(combo)
        result = ''.join(combo)
        if '..' not in result:
            return result

def mode9():  # رباعي
    allowed = list("abcdefghijklmnopqrstuvwxyz0123456789")
    while True:
        result = ''.join(random.choices(allowed, k=4))
        if '..' not in result:
            return result

def mode10():  # تربل

    print("enter 10 number")

    choice = input("Enter selection number: ").strip()

    if choice == "10":
        username = input("enter your user check: ").strip()
    elif choice.isdigit() and 1 <= int(choice) <= len(options):
        username = options[int(choice) - 1]
    else:
        print("Invalid selection.")
        return None

    if ".." in username:
        print(" There is a '..' in the username.")
        return None
    if not 2 <= len(username) <= 32:
        print(" error please enter 2 - 32 ")
        return None
    return username


def mode11():  # Test Webhook Mode
    test_username = "Webhook_Test"
    sendToWebhook(test_username)
    print(Fore.GREEN + f"                                                       ✅ Webhook test sent successfully.")
    time.sleep(2)
    exit()
    



def mode12():  # خروج
    exit()
# ======== اختيار نمط الصيد ========
print(  """                                                ⠀⠀
                                 ____  _                          __          __              __       
                                / __ \(_)_____________  _________/ /    _____/ /_  ___  _____/ /_____  _____        
                               / / / / / ___/ ___/ __ \/ ___/ __  /    / ___/ __ \/ _ \/ ___/ //_/ _ \/ ___/
                              / /_/ / (__  ) /__/ /_/ / /  / /_/ /    / /__/ / / /  __/ /__/ ,< /  __/ /    
                             /_____/_/____/\___/\____/_/   \____/     \___/_/ /_/\___/\___/_/|_|\___/_/
                                          
""")                                           
print( Fore.RED + """    
                                                             [by Fq & MF2 ] 

                                   [If u need Help join Discord > https://discord.gg/kMNhx7H8Mn]
""")  
 
print(Fore.RED + "                                                       [1]" + Fore.WHITE + "— Semi-Triple Repeated")
print(Fore.RED + "                                                       [2]" + Fore.WHITE + "— Semi-Double")
print(Fore.RED + "                                                       [3]" + Fore.WHITE + "— Four Digits")
print(Fore.RED + "                                                       [4]" + Fore.WHITE + "— Semi-Triple Digits")
print(Fore.RED + "                                                       [5]" + Fore.WHITE + "— Triple")
print(Fore.RED + "                                                       [6]" + Fore.WHITE + "— Regular + Repeated Semi-Triple")
print(Fore.RED + "                                                       [7]" + Fore.WHITE + "— Semi-Double (Dot)")
print(Fore.RED + "                                                       [8]" + Fore.WHITE + "— Semi-Double (Underscore)")
print(Fore.RED + "                                                       [9]" + Fore.WHITE + "— Quadruple")
print(Fore.RED + "                                                       [10]" + Fore.WHITE +"— User check")
print(Fore.RED + "                                                       [11]" + Fore.WHITE +"— Test Webhook")
print(Fore.RED + "                                                       [12]" + Fore.WHITE +"— Exit")



mode_choice = input( """                                                       Enter the style number: """ ).strip()
 
username_modes = {
    '1': mode1,
    '2': mode2,
    '3': mode3,
    '4': mode4,
    '5': mode5,
    '6': mode6,
    '7': mode7,
    '8': mode8,
    '9': mode9,
    '10': mode10,
    '11': mode11,
    '12': None
}



if mode_choice not in username_modes:
    print(Fore.RED + "                                                       Error: Invalid pattern number")
    exit()
    
# بعد اختيار النمط
if mode_choice == '11':
    def sendToWebhook(username):
        embed = {
            "title": "Available !",
            "description": f"**Username :** ``` ```",
            "color": 0
        }
        payload = {
            "content": " by **<@236749761955233792> everyone **" f" ``` ```",
        "username": WEBHOOK_NAME,
        "avatar_url": WEBHOOK_AVATAR_URL,
        "embeds": [embed]
        }
        try:
            requests.post(WEBHOOK_URL, json=payload)
            print(" Webhook test message sent successfully.")
        except Exception as e:
            print(f" Webhook test failed: {e}")
    sendToWebhook("TestUser")
    exit()

# النمط الخامس: إدخال يدوي
elif mode_choice == '10':
    fixed_username = mode10()
    if not fixed_username:
        exit()
    generateUsername = lambda: fixed_username
    show_stats = False

# النمط 12: خروج
elif mode_choice == '12':
    exit()

# باقي الأنماط
else:
    generateUsername = username_modes[mode_choice]

# ======== الفحص ========
def checkUsername():
    username = generateUsername()
    url = "https://discord.com/api/v9/unique-username/username-attempt-unauthed"
    headers = {
        "content-type": "application/json",
        "user-agent": "Mozilla/5.0"
    }
    jsondata = {"username": username}
    proxy = random.choice(proxies)
    try:
        res = session.post(url, headers=headers, json=jsondata,
                           proxies={"http": f"http://{proxy}", "https": f"http://{proxy}"}, timeout=10)
        Stats.checked += 1
        if res.status_code == 200:
            if res.json().get("taken"):
                Stats.taken += 1
            else:
                Stats.sniped += 1
                with open("hit.txt", "a", encoding="utf-8") as f:
                    f.write(f"{username}\n")
                sendToWebhook(username)
    except Exception:
        pass

def sendToWebhook(username):
    embed = {
        "title": "Available !",
        "description": f"**Username :** ```{username}```",
        "color": 0,
        "thumbnail": {
            "url": "https://cdn.discordapp.com/avatars/759484523900567573/5a17ef9104d95f13b24ab421636dd8a8.png?size=1024"
        },
        "footer": {
            "text": "this user for you !",
        }
    }
    payload = {
        "content": " by **<@236749761955233792> everyone **" f" ``` ```",
        "username": WEBHOOK_NAME,
        "avatar_url": WEBHOOK_AVATAR_URL,
        "embeds": [embed]
    }
    try:
        requests.post(WEBHOOK_URL, json=payload)
    except Exception as e:
        print(f"Webhook Error: {e}")

def loopThread():
    while True:
        checkUsername()

# ======== تشغيل الأداة ========
stats_thread = threading.Thread(target=print_stats)
stats_thread.daemon = True
stats_thread.start()

print('''\033[1;32m                                                       Starting...''')

threads = []
for _ in range(THREADS):
    t = threading.Thread(target=loopThread)
    t.daemon = True
    t.start()
    threads.append(t)

for t in threads:
    t.join()
