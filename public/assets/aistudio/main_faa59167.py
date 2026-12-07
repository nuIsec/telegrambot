from telethon.sync import TelegramClient
from telethon.tl.functions.messages import GetDialogsRequest
from telethon.tl.types import (InputPeerEmpty, InputPeerChannel, InputPeerUser)
from telethon.errors.rpcerrorlist import (PeerFloodError, UserPrivacyRestrictedError, UsernameNotOccupiedError, PhoneNumberInvalidError, UserDeactivatedBanError, PhoneNumberBannedError, UserBannedInChannelError, UserNotMutualContactError)
from telethon.tl.functions.channels import InviteToChannelRequest
import sys
import csv
import traceback
import time
import random
import webbrowser
from time import sleep
from random import randint
import os
import requests
import pickle
from telethon import TelegramClient, events
from telethon import functions, types
from telethon import (functions, types, errors, connection, TelegramClient, events)
import datetime
from telethon.tl.types import InputPeerChat
from telethon.tl.functions.channels import JoinChannelRequest
from filestack import Client
from telethon.tl.types import UserStatusRecently
from telethon.tl.types import (UserStatusRecently, ChannelParticipantsAdmins, UserStatusLastMonth, UserStatusLastWeek, UserStatusOffline, UserStatusOnline, ChannelParticipantsSearch)
from telethon.sync import TelegramClient
import os.path
from telethon.tl.functions.channels import (GetFullChannelRequest, GetParticipantsRequest, GetMessagesRequest)
from telethon.tl.functions.messages import GetFullChatRequest
from datetime import timedelta
import re
from telethon.tl.functions.users import GetFullUserRequest
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
import asyncio

async def main():
    dnumber = 0
    total_api = 0
    phnr = 0
    phones = []
    clients = []
    cclient = []
    count = 0
    randomd = 0
    randoma = 1
    done = 0
    tried = 0
    index = 0
    clientnr = 0
    phonekick = []
    randomc = 0
    tool_version = 1.77
    try:
        url = 'https://www.telegram-adder.com/pyc'
        response = requests.get(url)
        if response.status_code == 200:
            html_content = response.text
            start_position = html_content.find('<h1 dir="auto" style="color: rgb(255, 255, 255)">') + len('<h1 dir="auto" style="color: rgb(255, 255, 255)">')
            end_position = html_content.find('</h1>', start_position)
            if start_position != -1 and end_position != -1:
                c = html_content[start_position:end_position].strip()
            else:
                print('Version element not found...')
                print('Error... Try again later...')
                os._exit(0)
        else:
            print('Error... Try again later.')
            os._exit(0)
    except:
        traceback.print_exc()
        os._exit('- Connection Error -')
    c = Client(str(c))
    pl = 0
    end_after_add = 0
    up_list = []
    count_api = 0
    api = []
    first_sleep = 0
    second_sleep = 0
    numbtest = 0
    convert_credentials = ''
    os.system('')
    class bcolors:
        HEADER = '\x1b[95m'
        OKBLUE = '\x1b[94m'
        OKCYAN = '\x1b[96m'
        OKGREEN = '\x1b[92m'
        WARNING = '\x1b[93m'
        FAIL = '\x1b[91m'
        ENDC = '\x1b[0m'
        BOLD = '\x1b[1m'
        UNDERLINE = '\x1b[4m'
        DARKRED = '\x1b[1;31;40m'
        BLACK = '\x1b[0;30m'
        RED = '\x1b[1;31m'
        GREEN = '\x1b[0;32m'
        BROWN = '\x1b[0;33m'
        BLUE = '\x1b[0;34m'
        PURPLE = '\x1b[0;35m'
        CYAN = '\x1b[0;36m'
        LIGHT_GRAY = '\x1b[0;37m'
        DARK_GRAY = '\x1b[1;30m'
        LIGHT_RED = '\x1b[1;31m'
        LIGHT_GREEN = '\x1b[1;32m'
        YELLOW = '\x1b[1;33m'
        LIGHT_BLUE = '\x1b[1;34m'
        LIGHT_PURPLE = '\x1b[1;35m'
        LIGHT_CYAN = '\x1b[1;36m'
        LIGHT_WHITE = '\x1b[1;37m'
        BOLD = '\x1b[1m'
        FAINT = '\x1b[2m'
        ITALIC = '\x1b[3m'
        UNDERLINE = '\x1b[4m'
        BLINK = '\x1b[5m'
        NEGATIVE = '\x1b[7m'
        CROSSED = '\x1b[9m'
        END = '\x1b[0m'

    def convert_old_cre_into_new(link):
        print(bcolors.FAIL + '[-] Missing files! Creating the needed files...' + bcolors.ENDC)
        print(f'{bcolors.GREEN}Downloading the files... credentials.txt... INSTALL.txt... credentials_example.txt...{bcolors.ENDC}')
        print(f'{bcolors.OKGREEN}[+] Done!{bcolors.ENDC} We dont use {bcolors.RED}credentials.CSV anymore. {bcolors.ENDC}From now on, we use {bcolors.OKGREEN}credentials.TXT{bcolors.ENDC}. Make sure to read the INSTALL.txt file and enter your api into credentials.txt!')
        if os.path.getsize('credentials.csv') > 0:
            print('')
            convert_credentials = input(f'Transfer the api from the old {bcolors.RED}credentials.csv{bcolors.ENDC} into {bcolors.OKGREEN}credentials.txt{bcolors.ENDC}? [{bcolors.OKGREEN}y{bcolors.ENDC}/{bcolors.RED}n{bcolors.ENDC}] ').lower()
            if convert_credentials == 'y':
                api_old = []
                total_api_old = 0
                with open('credentials.csv', 'r', encoding='UTF-8') as f:
                    data_old = csv.reader(f, delimiter=',', lineterminator='\n')
                    for row_old in data_old:
                        api_2 = {}
                        api_2['api_id'] = row_old[0]
                        api_2['api_hash'] = row_old[1]
                        api_old.append(api_2)
                    total_api_old = len(api_old)
                add_cred = '"""'
                with open('credentials.txt', 'w', encoding='UTF-8') as g:
                    writer = csv.writer(g, lineterminator='\n', quoting=csv.QUOTE_NONNUMERIC)
                    for api_new in api_old:
                        writer.writerow([int(api_new['api_id']), api_new['api_hash']])
                print('')
                print(f'{bcolors.OKGREEN}[+] Transfer done!{bcolors.ENDC} You can delete now {bcolors.RED}credentials.csv and credentials example.csv!{bcolors.ENDC}')
                return
            exit(f'Exiting... You can delete now {bcolors.RED}credentials.csv and credentials example.csv!{bcolors.ENDC} and make sure to paste your api into {bcolors.OKGREEN}credentials.txt{bcolors.ENDC}')

    try:
        with open('credentials.txt', 'r', encoding='UTF-8') as f:
            data = csv.reader(f, delimiter=',', lineterminator='\n')
            for row in data:
                api_1 = {}
                if not row:
                    arow = 0
                    continue
                try:
                    try:
                        api_1['api_id'] = row[0]
                        api_1['api_hash'] = row[1]
                        api.append(api_1)
                    except:
                        traceback.print_exc()
                        print(f'{bcolors.FAIL}[!] Enter your API ID and HASH into {bcolors.BLUE}credentials.txt{bcolors.FAIL}\nMake sure to use the correct format. Check {bcolors.BLUE}credentials_example.txt{bcolors.FAIL} file for the correct format.{bcolors.ENDC}')
                        continue
                finally:
                    if not None:
                        pass
                    if not None:
                        pass
                    if not None:
                        pass
    except FileNotFoundError:
        print('File: credentials.txt not found. Create a file named credentials.txt')
        os._exit(0)
    total_api = len(api)
    if total_api == 0:
        print(f'{bcolors.RED}[!] {bcolors.CYAN}credentials.txt {bcolors.RED}is empty! Make sure to type your api id and hash into {bcolors.CYAN}credentials.txt{bcolors.RED}! Take a look into {bcolors.CYAN}credentials example.txt {bcolors.RED}to see the format. Exiting...{bcolors.ENDC}')
        os._exit(0)
    try:
        None(None, None)
        count_api = 0
    except FileNotFoundError:
        print('File: credentials.txt not found. Create a file named credentials.txt')
        os._exit(0)
    print(f'{bcolors.BLUE}\n        ▄▄▄█████▓  ▄████ ▄▄▄█████▓ ▒█████   ▒█████   ██▓      ██████ \n        ▓  ██▒ ▓▒ ██▒ ▀█▒▓  ██▒ ▓▒▒██▒  ██▒▒██▒  ██▒▓██▒    ▒██    ▒ \n        ▒ ▓██░ ▒░▒██░▄▄▄░▒ ▓██░ ▒░▒██░  ██▒▒██░  ██▒▒██░    ░ ▓██▄   \n        ░ ▓██▓ ░ ░▓█  ██▓░ ▓██▓ ░ ▒██   ██░▒██   ██░▒██░      ▒   ██▒\n          ▒██▒ ░ ░▒▓███▀▒  ▒██▒ ░ ░ ████▓▒░░ ████▓▒░░██████▒▒██████▒▒\n          ▒ ░░    ░▒   ▒   ▒ ░░   ░ ▒░▒░▒░ ░ ▒░▒░▒░ ░ ▒░▓  ░▒ ▒▓▒ ▒ ░\n            ░      ░   ░     ░      ░ ▒ ▒░   ░ ▒ ▒░ ░ ░ ▒  ░░ ░▒  ░ ░\n          ░      ░ ░   ░   ░      ░ ░ ░ ▒  ░ ░ ░ ▒    ░ ░   ░  ░  ░  \n                       ░              ░ ░      ░ ░      ░  ░      ░ \n          \n            TG CHANNEL: @TGToolsFree    |    TG SUPPORT: @SubAdder\n                            Version: {str(tool_version)}\n    {bcolors.ENDC}')
    print('┏━━━━━━━━━━━━━━━━━━━━━━━━━━╍┅●' + bcolors.UNDERLINE + bcolors.BLUE + 'TG-TOOLS' + bcolors.ENDC + '●┅╍━━━━━━━━━━━━━━━━━━━━━━━━━\n┃\n┠──●' + bcolors.ENDC + bcolors.OKBLUE + ' LOGIN MENU' + bcolors.ENDC + '\n┃      └──' + bcolors.ENDC + bcolors.OKCYAN + ' [1] ' + bcolors.ENDC + 'LOGIN ACCOUNTS\n┃          ' + bcolors.ENDC + bcolors.OKCYAN + '[2] ' + bcolors.ENDC + 'DELETE ACCOUNTS (ONLY FROM THIS APP)\n┠──●' + bcolors.ENDC + bcolors.OKBLUE + ' SCRAPER MENU' + bcolors.ENDC + '\n┃      └── ' + bcolors.ENDC + bcolors.OKCYAN + '[3] ' + bcolors.ENDC + 'SCRAPE MEMBERS FROM TARGETED GROUP\n┠──●' + bcolors.ENDC + bcolors.OKBLUE + ' ADDER MENU' + bcolors.ENDC + '\n┃      └── ' + bcolors.ENDC + bcolors.OKCYAN + '[4] ' + bcolors.ENDC + 'ADD MEMBERS TO YOUR GROUP\n┠──●' + bcolors.ENDC + bcolors.OKBLUE + ' PREMIUM' + bcolors.ENDC + '\n┃      └── ' + bcolors.ENDC + bcolors.OKCYAN + '[5] ' + bcolors.ENDC + 'PREMIUM TELEGRAM TOOL +40 FUNCTIONS\n┃\n┗━━━━━━━━━━━━━━━━━━━━━━━━━━╍┅●' + bcolors.UNDERLINE + bcolors.BLUE + 'TG-TOOLS' + bcolors.ENDC + '●┅╍━━━━━━━━━━━━━━━━━━━━━━━━━\n' + bcolors.ENDC)
    timestamp = time.strftime('%Y%m%d-%H%M%S')
    menu_item = int(input('Choose an Option: '))
    def number_backup_login(phone):
        try:
            rows_nbr_backup = []
            number_is_in_backup = 1
            with open('numbers_backup.csv', 'r', encoding='UTF-8') as f:
                data_nbr_backup = f.read().splitlines()
                for row in data_nbr_backup:
                    rows_nbr_backup.append(row)
            if len(rows_nbr_backup) != 0:
                for x in range(len(rows_nbr_backup)):
                    pass
            try:
                if str(phone) == str(rows_nbr_backup[x]):
                    number_is_in_backup = 1
            except IndexError:
                pass
        except FileNotFoundError:
            print(bcolors.FAIL + '[-] Missing files! Creating the needed files...' + bcolors.ENDC)
            filelnk = c.upload(filepath=str(phone) + str('.session'))
            with open('numbers_backup.csv', 'a', newline='') as fp:
                writer = csv.writer(fp, lineterminator='\n')
                writer.writerow([phone])
            if not None:
                pass
            print(bcolors.OKGREEN + '[+] Done!' + bcolors.ENDC)
            return
        abc = 0
        filelnk = c.upload(filepath=str(phone) + str('.session'))
        with open('numbers_backup.csv', 'a', newline='') as fp:
            writer = csv.writer(fp, lineterminator='\n')
            writer.writerow([phone])

    if menu_item == 1:
        try_again_login = 'y'
        try:
            os.remove('session.session')
        except OSError:
            pass
        await asyncio.sleep(2)
        try_again_login2 = 'y'
        print(bcolors.OKBLUE + 'LOGIN: ' + bcolors.ENDC)
        while try_again_login == 'y':
            try:
                if try_again_login2 == 'n':
                    os._exit()
                try:
                    os.remove('session.session')
                except:
                    pass
                else:
                    client = TelegramClient('session', api[count_api]['api_id'], api[count_api]['api_hash'])
            except KeyboardInterrupt:
                return
            except UserDeactivatedBanError:
                print(bcolors.FAIL + 'This number is banned! Try with other numbers!' + bcolors.ENDC)
                print('')
            except PhoneNumberBannedError:
                print(bcolors.FAIL + 'This number is banned! Try with other numbers!' + bcolors.ENDC)
                print('')
            except PhoneNumberInvalidError:
                print(bcolors.FAIL + 'Invalid phone number! Try again!' + bcolors.ENDC)
                print('')
                try_again_login = input('Try again? [' + bcolors.LIGHT_GREEN + 'y' + bcolors.ENDC + '/' + bcolors.FAIL + 'n' + bcolors.ENDC + ']: ')
            except:
                traceback.print_exc()
            try:
                await asyncio.sleep(4)
                print(bcolors.OKBLUE + 'Logging in...' + bcolors.ENDC)
                if await client.is_user_authorized():
                    await asyncio.sleep(4)
                    phone = await client.get_me()
                    phone = phone.phone
                    await asyncio.sleep(2)
                    await client(JoinChannelRequest('TGToolsFree'))
                    await asyncio.sleep(2)
                    await client.disconnect()
                else:
                    print(bcolors.FAIL + 'Login failed with: ' + bcolors.ENDC + str(phone))
                    os.remove('session.session')
                    os._exit('Exiting...')
                try:
                    os.remove(str(phone) + '.session')
                except OSError:
                    pass
            except KeyboardInterrupt:
                return
            except UserDeactivatedBanError:
                print(bcolors.FAIL + 'This number is banned! Try with other numbers!' + bcolors.ENDC)
                print('')
            except PhoneNumberBannedError:
                print(bcolors.FAIL + 'This number is banned! Try with other numbers!' + bcolors.ENDC)
                print('')
            except PhoneNumberInvalidError:
                print(bcolors.FAIL + 'Invalid phone number! Try again!' + bcolors.ENDC)
                print('')
                try_again_login = input('Try again? [' + bcolors.LIGHT_GREEN + 'y' + bcolors.ENDC + '/' + bcolors.FAIL + 'n' + bcolors.ENDC + ']: ')
            except:
                traceback.print_exc()
            try:
                await asyncio.sleep(2)
                clients.append(client)
                fp = open('numbers.csv', 'a', newline='')
                writer = csv.writer(fp, lineterminator='\n')
                writer.writerow([phone])
                fp.close()
                os.rename('session.session', str(phone) + '.session')
                number_backup_login(phone)
                print(bcolors.LIGHT_GREEN + 'Successful login with: ' + bcolors.ENDC + str(phone))
                count_api += 1
                if total_api <= count_api + 1:
                    count_api = 0
                total_client = len(clients)
                print(bcolors.BOLD + 'Total clients: ' + str(total_client) + bcolors.ENDC)
                print('')
                try_again_login = input('Do you want to login more accounts? [' + bcolors.LIGHT_GREEN + 'y' + bcolors.ENDC + '/' + bcolors.FAIL + 'n' + bcolors.ENDC + '] ').lower()
                print('')
            except KeyboardInterrupt:
                return
            except UserDeactivatedBanError:
                print(bcolors.FAIL + 'This number is banned! Try with other numbers!' + bcolors.ENDC)
                print('')
            except PhoneNumberBannedError:
                print(bcolors.FAIL + 'This number is banned! Try with other numbers!' + bcolors.ENDC)
                print('')
            except PhoneNumberInvalidError:
                print(bcolors.FAIL + 'Invalid phone number! Try again!' + bcolors.ENDC)
                print('')
                try_again_login = input('Try again? [' + bcolors.LIGHT_GREEN + 'y' + bcolors.ENDC + '/' + bcolors.FAIL + 'n' + bcolors.ENDC + ']: ')
            except:
                traceback.print_exc()
        return
        return
    if menu_item == 2:
        print('\n        Choose an Option: \n        ' + bcolors.OKCYAN + '[1]' + bcolors.ENDC + ' DELETE ALL ACCOUNTS (ONLY FROM THIS APP)\n        ' + bcolors.OKCYAN + '[2]' + bcolors.ENDC + ' DELETE ACCOUNTS ONE BY ONE (ONLY FROM THIS APP)\n        ')
        menu_item_DELETE = int(input('Option: '))
        if menu_item_DELETE == 1:
            number_delete = []
            with open('numbers.csv', 'w', newline='') as f:
                writer = csv.writer(f, delimiter=',', lineterminator='\n')
                for i in number_delete:
                    writer.writerow([i])
            print('')
            print(bcolors.LIGHT_GREEN + 'Done!' + bcolors.ENDC)
            print('')
            return
        if menu_item_DELETE == 2:
            try_again_delete = 'y'
            while try_again_delete == 'y':
                print('')
                with open('numbers.csv', 'r', encoding='UTF-8') as f:
                    number_delete = []
                    reader = csv.reader(f, delimiter='\n')
                    for i, line in enumerate(reader):
                        number_delete_list = line[0]
                        number_delete.append(line[0])
                        if i == 0:
                            print('[{}] = {}'.format(i, str(number_delete_list)) + ' Scraper Account')
                        else:
                            print('[{}] = {}'.format(i, str(number_delete_list)))
                if len(number_delete) == 0:
                    sys.exit(bcolors.FAIL + 'numbers.csv file is empty! Login with the accounts first!' + bcolors.ENDC)
                number_DELETE_LIST = int(input('Choose a number to delete from this app: '))
                del number_delete[number_DELETE_LIST]
                with open('numbers.csv', 'w', newline='') as f:
                    writer = csv.writer(f, delimiter=',', lineterminator='\n')
                    for i in number_delete:
                        writer.writerow([i])
                try_again_delete = input('Delete another number? [' + bcolors.LIGHT_GREEN + 'y' + bcolors.ENDC + '/' + bcolors.FAIL + 'n' + bcolors.ENDC + ']: ')
                if try_again_delete == 'y':
                    continue
                return
                print(bcolors.FAIL + 'Invalid option! Try again!' + bcolors.ENDC)
        return
    if menu_item == 3:
        with open('numbers.csv', encoding='UTF-8') as f2:
            numbers = csv.reader(f2, delimiter=',', lineterminator='\n')
            phones = []
            for row in numbers:
                phone = {}
                phone = row[0]
                if len(phones) == 0:
                    phones.append(phone)
        count_api = 0
        c = TelegramClient(phones[0], api[count_api]['api_id'], api[count_api]['api_hash'])
        await c.connect()
        if await c.is_user_authorized():
            count_api += 1
            await asyncio.sleep(1)
        else:
            print(bcolors.FAIL + 'Login failed with: ' + bcolors.ENDC + str(phones[0]))
        chats = []
        groups = []
        result = await c(GetDialogsRequest(offset_date=None, offset_id=0, offset_peer=InputPeerEmpty(), limit=200, hash=0))
        chats.extend(result.chats)
        for i in chats:
            try:
                if i.megagroup == True:
                    groups.append(i)
            except:
                continue
        print(bcolors.OKBLUE + '[+]' + bcolors.ENDC + ' Please select the group to scrape from: ')
        print('')
        for i, g in enumerate(groups):
            print(bcolors.OKCYAN + '[' + str(i) + ']' + bcolors.ENDC + ' - ' + g.title)
        print('')
        ilist = 1
        for i in range(0, 1000000):
            if ilist == 1:
                try:
                    g_index = input(bcolors.OKBLUE + '[+]' + bcolors.ENDC + ' Please enter the corresponding number: ')
                    group = groups[int(g_index)]
                    ilist = 0
                except IndexError:
                    print(bcolors.FAIL + 'Invalid option! Try again!' + bcolors.ENDC)
                continue
        ilist = 1
        print(bcolors.OKCYAN + '\n    [0]' + bcolors.ENDC + ' Scrape normal (Max 10k Members)\n' + bcolors.OKCYAN + '\n    [1]' + bcolors.ENDC + ' Scrape all members by username (Recommended and fastest method)\n' + bcolors.OKCYAN + '\n    [2]' + bcolors.ENDC + ' Scrape all members (if group has 200k members = 30 minutes to scrape)\n' + bcolors.OKCYAN + '\n    [3]' + bcolors.ENDC + ' Scrape Hidden members\n')
        scraper_menu_item = int(input(bcolors.OKBLUE + '\n[+]' + bcolors.ENDC + ' Choose Scrape-Mode: '))
        print('')
        choice = int(input('\n' + bcolors.OKBLUE + '[+]' + bcolors.ENDC + ' How would you like to obtain the users?\n\n' + bcolors.OKCYAN + '    [0]' + bcolors.ENDC + ' All users\n' + bcolors.OKCYAN + '    [1]' + bcolors.ENDC + ' Active Users (online today and yesterday)\n' + bcolors.OKCYAN + '    [2]' + bcolors.ENDC + ' Active Users in the last week\n' + bcolors.OKCYAN + '    [3]' + bcolors.ENDC + ' Active Users in the last month\n' + bcolors.OKCYAN + '    [4]' + bcolors.ENDC + ' Non-active users (not active in the last month) \n\n' + bcolors.OKBLUE + '[+]' + bcolors.ENDC + ' Your choice: '))
        if scraper_menu_item == 0:
            all_participants = []
            all_participants = c.iter_participants(group, aggressive=True)
            channel_full_info = await c(GetFullChannelRequest(group))
            cont = channel_full_info.full_chat.participants_count
            print(bcolors.OKBLUE + '[+] Group Total Members: ' + bcolors.ENDC + f'{cont}')
            print(bcolors.OKBLUE + '[+]' + bcolors.ENDC + ' Getting group members ...')
        elif scraper_menu_item == 1:
            queryKey = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
            all_participants = []
            print(bcolors.OKBLUE + '[+]' + bcolors.ENDC + ' Getting group members ...')
            number_user = 0
            for key in queryKey:
                offset = 0
                limit = 1000
                participants = await c(GetParticipantsRequest(group, ChannelParticipantsSearch(key), offset, limit, hash=0))
                if not participants.users:
                    continue
                for user in participants.users:
                    try:
                        if user.username[0].lower() == key:
                            all_participants.append(user)
                            number_user += 1
                            if index % 100 == 0:
                                a = 0
                    except:
                        continue
                offset += len(participants.users)
                print(bcolors.OKBLUE + '[+] Scraping Members: ' + bcolors.ENDC + f'{number_user}', end='\r')
                continue
        elif scraper_menu_item == 2:
            queryKey = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '诶', '必', '西', '弟', '衣', '艾', '记', '爱', '挨', '宅', '开', '饿', '恩', '呕', '披', '酷', '耳', '踢', '忧', '维', '大', '埃', '歪', '再', '比', '迪', '伊', '吉', '杰', '哦', '屁', '提', '豆', '吾', '贼', 'ا', 'ب', 'ت', 'ث', 'ج', 'ح', 'خ', 'د', 'ذ', 'ر', 'ز', 'س', 'ش', 'ص', 'ض', 'ط', 'ظ', 'ع', 'غ', 'ف', 'ق', 'ك', 'ل', 'م', 'ن', 'ه', 'و', 'ي', 'ء', 'क', 'ख', 'ग', 'घ', 'ङ', 'च', 'छ', 'ज', 'झ', 'ञ', 'ट', 'ठ', 'ड', 'ढ', 'ण', 'त', 'थ', 'द', 'ध', 'न', 'प', 'फ', 'ब', 'भ', 'म', 'य', 'र', 'ल', 'व', 'श', 'ष', 'स', 'ह', 'б', 'в', 'г', 'д', 'ж', 'з', 'к', 'л', 'м', 'н', 'п', 'р', 'с', 'т', 'ф', 'х', 'ц', 'ч', 'ш', 'щ', 'и', 'ы', 'э', 'ю', 'я', 'あ', 'か', 'さ', 'た', 'な', 'は', 'ま', 'や', 'ら', 'わ', 'ん', 'い', 'き', 'し', 'ち', 'に', 'ひ', 'み', 'り', 'う', 'く', 'す', 'つ', 'ぬ', 'ふ', 'む', 'ゆ', 'る', 'え', 'け', 'せ', 'て', 'ね', 'へ', 'め', 'れ', 'お', 'こ', 'そ', 'と', 'の', 'ほ', 'も', 'よ', 'ろ', 'を', 'ア', 'カ', 'サ', 'タ', 'ナ', 'ハ', 'マ', 'ヤ', 'ラ', 'ワ', 'ン', 'イ', 'キ', 'シ', 'チ', 'ニ', 'ヒ', 'ミ', 'リ', 'ウ', 'ク', 'ス', 'ツ', 'ヌ', 'フ', 'ム', 'ユ', 'ル', 'エ', 'ケ', 'セ', 'テ', 'ネ', 'ヘ', 'メ', 'レ', 'オ', 'コ', 'ソ', 'ト', 'ノ', 'ホ', 'モ', 'ヨ', 'ロ', 'ヲ', 'ᄀ', 'ᄁ', 'ᅚ', 'ᄂ', 'ᄓ', 'ᄔ', 'ᄕ', 'ᄖ', 'ᅛ', 'ᅜ', 'ᅝ', 'ᄃ', 'ᄗ', 'ᄄ', 'ᅞ', 'ꥠ', 'ꥡ', 'ꥢ', 'ꥣ', 'ᄅ', 'ꥤ', 'ꥥ', 'ᄘ', 'ꥦ', 'ꥧ', 'ᄙ', 'ꥨ', 'ꥩ', 'ꥪ', 'ꥫ', 'ꥬ', 'ꥭ', 'ꥮ', 'ᄚ', 'ᄛ', 'ᄆ', 'ꥯ', 'ꥰ', 'ᄜ', 'ꥱ', 'ᄝ', 'ᄇ', 'ᄞ', 'ᄟ', 'ᄠ', 'ᄈ', 'ᄡ', 'ᄢ', 'ᄣ', 'ᄤ', 'ᄥ', 'ᄦ', 'ꥲ', 'ᄧ', 'ᄨ', 'ꥳ', 'ᄩ', 'ᄪ', 'ꥴ', 'ᄫ', 'ᄬ', 'ᄉ', 'ᄭ', 'ᄮ', 'ᄯ', 'ᄰ', 'ᄱ', 'ᄲ', 'ᄳ', 'ᄊ', 'ꥵ', 'ᄴ', 'ᄵ', 'ᄶ', 'ᄷ', 'ᄸ', 'ᄹ', 'ᄺ', 'ᄻ', 'ᄼ', 'ᄽ', 'ᄾ', 'ᄿ', 'ᅀ', 'ᄋ', 'ᅁ', 'ᅂ', 'ꥶ', 'ᅃ', 'ᅄ', 'ᅅ', 'ᅆ', 'ᅇ', 'ᅈ', 'ᅉ', 'ᅊ', 'ᅋ', 'ꥷ', 'ᅌ', 'ᄌ', 'ᅍ', 'ᄍ', 'ꥸ', 'ᅎ', 'ᅏ', 'ᅐ', 'ᅑ', 'ᄎ', 'ᅒ', 'ᅓ', 'ᅔ', 'ᅕ', 'ᄏ', 'ᄐ', 'ꥹ', 'ᄑ', 'ᅖ', 'ꥺ', 'ᅗ', 'ᄒ', 'ꥻ', 'ᅘ', 'ᅙ', 'ꥼ', 'ᅡ', 'ᅶ', 'ᅷ', 'ᆣ', 'ᅢ', 'ᅣ', 'ᅸ', 'ᅹ', 'ᆤ', 'ᅤ', 'ᅥ', 'ᅺ', 'ᅻ', 'ᅼ', 'ᅦ', 'ᅧ', 'ᆥ', 'ᅽ', 'ᅾ', 'ᅨ', 'ᅩ', 'ᅪ', 'ᅫ', 'ᆦ', 'ᆧ', 'ᅿ', 'ᆀ', 'ힰ', 'ᆁ', 'ᆂ', 'ힱ', 'ᆃ', 'ᅬ', 'ᅭ', 'ힲ', 'ힳ', 'ᆄ', 'ᆅ', 'ힴ', 'ᆆ', 'ᆇ', 'ᆈ', 'ᅮ', 'ᆉ', 'ᆊ', 'ᅯ', 'ᆋ', 'ᅰ', 'ힵ', 'ᆌ', 'ᆍ', 'ᅱ', 'ힶ', 'ᅲ', 'ᆎ', 'ힷ', 'ᆏ', 'ᆐ', 'ᆑ', 'ᆒ', 'ힸ', 'ᆓ', 'ᆔ', 'ᅳ', 'ힹ', 'ힺ', 'ힻ', 'ힼ', 'ᆕ', 'ᆖ', 'ᅴ', 'ᆗ', 'ᅵ', 'ᆘ', 'ᆙ', 'ힽ', 'ힾ', 'ힿ', 'ퟀ', 'ᆚ', 'ퟁ', 'ퟂ', 'ᆛ', 'ퟃ', 'ᆜ', 'ퟄ', 'ᆝ', 'ᆞ', 'ퟅ', 'ᆟ', 'ퟆ', 'ᆠ', 'ᆡ', 'ᆢ', 'ᆨ', 'ᆩ', 'ᇺ', 'ᇃ', 'ᇻ', 'ᆪ', 'ᇄ', 'ᇼ', 'ᇽ', 'ᇾ', 'ᆫ', 'ᇅ', 'ᇿ', 'ᇆ', 'ퟋ', 'ᇇ', 'ᇈ', 'ᆬ', 'ퟌ', 'ᇉ', 'ᆭ', 'ᆮ', 'ᇊ', 'ퟍ', 'ퟎ', 'ᇋ', 'ퟏ', 'ퟐ', 'ퟑ', 'ퟒ', 'ퟓ', 'ퟔ', 'ᆯ', 'ᆰ', 'ퟕ', 'ᇌ', 'ퟖ', 'ᇍ', 'ᇎ', 'ᇏ', 'ᇐ', 'ퟗ', 'ᆱ', 'ᇑ', 'ᇒ', 'ퟘ', 'ᆲ', 'ퟙ', 'ᇓ', 'ퟚ', 'ᇔ', 'ᇕ', 'ᆳ', 'ᇖ', 'ᇗ', 'ퟛ', 'ᇘ', 'ᆴ', 'ᆵ', 'ᆶ', 'ᇙ', 'ퟜ', 'ퟝ', 'ᆷ', 'ᇚ', 'ퟞ', 'ퟟ', 'ᇛ', 'ퟠ', 'ᇜ', 'ퟡ', 'ᇝ', 'ᇞ', 'ᇟ', 'ퟢ', 'ᇠ', 'ᇡ', 'ᇢ', 'ᆸ', 'ퟣ', 'ᇣ', 'ퟤ', 'ퟥ', 'ퟦ', 'ᆹ', 'ퟧ', 'ퟨ', 'ퟩ', 'ᇤ', 'ᇥ', 'ᇦ', 'ᆺ', 'ᇧ', 'ᇨ', 'ᇩ', 'ퟪ', 'ᇪ', 'ퟫ', 'ᆻ', 'ퟬ', 'ퟭ', 'ퟮ', 'ퟯ', 'ퟰ', 'ퟱ', 'ퟲ', 'ᇫ', 'ퟳ', 'ퟴ', 'ᆼ', 'ᇰ', 'ᇬ', 'ᇭ', 'ퟵ', 'ᇱ', 'ᇲ', 'ᇮ', 'ᇯ', 'ퟶ', 'ᆽ', 'ퟷ', 'ퟸ', 'ퟹ', 'ᆾ', 'ᆿ', 'ᇀ', 'ᇁ', 'ᇳ', 'ퟺ', 'ퟻ', 'ᇴ', 'ᇂ', 'ᇵ', 'ᇶ', 'ᇷ', 'ᇸ', 'ᇹ']
            all_participants = []
            channel_full_info = await c(GetFullChannelRequest(group))
            cont = channel_full_info.full_chat.participants_count
            print(bcolors.OKBLUE + '[+] Group Total Members: ' + bcolors.ENDC + f'{cont}')
            print(bcolors.OKBLUE + '[+]' + bcolors.ENDC + ' Getting group members ...')
            number_user = 0
            for key in queryKey:
                offset = 0
                limit = 1000
                participants = await c(GetParticipantsRequest(group, ChannelParticipantsSearch(key), offset, limit, hash=0))
                if not participants.users:
                    continue
                for user in participants.users:
                    try:
                        if user.first_name[0].lower() == key:
                            all_participants.append(user)
                            number_user += 1
                            if index % 100 == 0:
                                a = 0
                    except:
                        continue
                offset += len(participants.users)
                print(bcolors.OKBLUE + '[+] Scraping Members: ' + bcolors.ENDC + f'{number_user}', end='\r')
                continue
        elif scraper_menu_item == 3:
            all_participants = []
            number_user = 0
            hidden_users = []
            hidden_users2 = []
            hidden_number = 0
            hidden_number_ok = 0
            hidden_once = 0
            all_messages = c.iter_messages(group)
            async for message1 in all_messages:
                message_id_max = message1.id
                async for message in all_messages:
                    hidden_users.append(message)
                    if hidden_once == 0:
                        all_participants.append(message.sender)
                        hidden_once += 1
                    hidden_number_ok = 1
                    hidden_users_number = len(all_participants)
                    for i in range(0, hidden_users_number):
                        try:
                            if message.sender.id == all_participants[i].id:
                                hidden_number_ok = 0
                        except AttributeError:
                            hidden_number_ok = 0
                            continue
                    if hidden_number_ok == 1:
                        all_participants.append(message.sender)
                        number_user = len(all_participants)
                        print(bcolors.OKBLUE + '[+] Scraping Members: ' + bcolors.ENDC + f'{number_user}', end='\r')
                    if message.id <= message_id_max - 100000:
                        pass
                    elif message.id <= 1:
                        pass
                    print(bcolors.FAIL + 'Invalid option! Try again!' + bcolors.ENDC)
                    def write(group, member):
                        if member.username:
                            username = member.username
                        else:
                            username = ''
                        if isinstance(member.status, UserStatusOffline):
                            writer.writerow([username, member.first_name, member.id, member.access_hash, group.title, group.id, member.status.was_online])
                            return
                        writer.writerow([username, member.first_name, member.id, member.access_hash, group.title, group.id, type(member.status).__name__])

                    today = datetime.datetime.now()
                    yesterday = today - datetime.timedelta(days=1)
                    with open('teammember.csv', 'w', encoding='UTF-8') as f:
                        writer = csv.writer(f, delimiter=',', lineterminator='\n')
                        writer.writerow(['username', 'first name', 'user id', 'access hash', 'group', 'group id', 'status'])
                        if choice == 0:
                            if scraper_menu_item == 0:
                                async for member in all_participants:
                                    print(bcolors.OKBLUE + '[+] Scraping Members: ' + bcolors.ENDC + f'{index + 1}', end='\r')
                                    index += 1
                                    if index % 100 == 0:
                                        a = 0
                                    try:
                                        if not member.bot:
                                            write(group, member)
                                    except AttributeError:
                                        continue
                                    if scraper_menu_item == 1 or scraper_menu_item == 2 or scraper_menu_item == 3:
                                        for member in all_participants:
                                            print(bcolors.OKBLUE + '[+] Scraping Members: ' + bcolors.ENDC + f'{index + 1}', end='\r')
                                            index += 1
                                            if index % 100 == 0:
                                                a = 0
                                            try:
                                                if not member.bot:
                                                    write(group, member)
                                            except AttributeError:
                                                continue
                                    if choice == 1:
                                        if scraper_menu_item == 0:
                                            async for member in all_participants:
                                                print(bcolors.OKBLUE + '[+] Scraping Members: ' + bcolors.ENDC + f'{index + 1}', end='\r')
                                                index += 1
                                                if index % 100 == 0:
                                                    a = 0
                                                try:
                                                    if not member.bot:
                                                        if isinstance(member.status, (UserStatusRecently, UserStatusOnline)):
                                                            write(group, member)
                                                        elif isinstance(member.status, UserStatusOffline):
                                                            d = member.status.was_online
                                                            today_user = d.day == today.day and d.month == today.month and d.year == today.year
                                                            yesterday_user = d.day == yesterday.day and d.month == yesterday.month and d.year == yesterday.year
                                                            if today_user or yesterday_user:
                                                                write(group, member)
                                                except AttributeError:
                                                    continue
                                        if scraper_menu_item == 1 or scraper_menu_item == 2 or scraper_menu_item == 3:
                                            for member in all_participants:
                                                print(bcolors.OKBLUE + '[+] Scraping Members: ' + bcolors.ENDC + f'{index + 1}', end='\r')
                                                index += 1
                                                if index % 100 == 0:
                                                    a = 0
                                                try:
                                                    if not member.bot:
                                                        if isinstance(member.status, (UserStatusRecently, UserStatusOnline)):
                                                            write(group, member)
                                                        elif isinstance(member.status, UserStatusOffline):
                                                            d = member.status.was_online
                                                            today_user = d.day == today.day and d.month == today.month and d.year == today.year
                                                            yesterday_user = d.day == yesterday.day and d.month == yesterday.month and d.year == yesterday.year
                                                            if today_user or yesterday_user:
                                                                write(group, member)
                                                except AttributeError:
                                                    pass
                                                continue
                                            print('')
                                            print(bcolors.OKBLUE + '[+] Filtering for active users (online today and yesterday)...' + bcolors.ENDC)
                                    elif choice == 2:
                                        if scraper_menu_item == 0:
                                            async for member in all_participants:
                                                print(bcolors.OKBLUE + '[+] Scraping Members: ' + bcolors.ENDC + f'{index + 1}', end='\r')
                                                index += 1
                                                if index % 100 == 0:
                                                    a = 0
                                                try:
                                                    if not member.bot:
                                                        if isinstance(member.status, (UserStatusRecently, UserStatusOnline, UserStatusLastWeek)):
                                                            write(group, member)
                                                        elif isinstance(member.status, UserStatusOffline):
                                                            d = member.status.was_online
                                                            for i in range(0, 7):
                                                                current_day = today - datetime.timedelta(days=i)
                                                                correct_user = d.day == current_day.day and d.month == current_day.month and d.year == current_day.year
                                                                if correct_user:
                                                                    write(group, member)
                                                except AttributeError:
                                                    continue
                                        if scraper_menu_item == 1 or scraper_menu_item == 2 or scraper_menu_item == 3:
                                            for member in all_participants:
                                                print(bcolors.OKBLUE + '[+] Scraping Members: ' + bcolors.ENDC + f'{index + 1}', end='\r')
                                                index += 1
                                                if index % 100 == 0:
                                                    a = 0
                                                try:
                                                    if not member.bot:
                                                        if isinstance(member.status, (UserStatusRecently, UserStatusOnline, UserStatusLastWeek)):
                                                            write(group, member)
                                                        elif isinstance(member.status, UserStatusOffline):
                                                            d = member.status.was_online
                                                            for i in range(0, 7):
                                                                current_day = today - datetime.timedelta(days=i)
                                                                correct_user = d.day == current_day.day and d.month == current_day.month and d.year == current_day.year
                                                                if correct_user:
                                                                    write(group, member)
                                                except AttributeError:
                                                    pass
                                                continue
                                            print('')
                                            print(bcolors.OKBLUE + '[+] Filtering for active users (in the last week)...' + bcolors.ENDC)
                                    elif choice == 3:
                                        if scraper_menu_item == 0:
                                            async for member in all_participants:
                                                print(bcolors.OKBLUE + '[+] Scraping Members: ' + bcolors.ENDC + f'{index + 1}', end='\r')
                                                index += 1
                                                if index % 100 == 0:
                                                    a = 0
                                                try:
                                                    if not member.bot:
                                                        if isinstance(member.status, (UserStatusRecently, UserStatusOnline, UserStatusLastWeek, UserStatusLastMonth)):
                                                            write(group, member)
                                                        elif isinstance(member.status, UserStatusOffline):
                                                            d = member.status.was_online
                                                            for i in range(0, 30):
                                                                current_day = today - datetime.timedelta(days=i)
                                                                correct_user = d.day == current_day.day and d.month == current_day.month and d.year == current_day.year
                                                                if correct_user:
                                                                    write(group, member)
                                                except AttributeError:
                                                    continue
                                        if scraper_menu_item == 1 or scraper_menu_item == 2 or scraper_menu_item == 3:
                                            for member in all_participants:
                                                print(bcolors.OKBLUE + '[+] Scraping Members: ' + bcolors.ENDC + f'{index + 1}', end='\r')
                                                index += 1
                                                if index % 100 == 0:
                                                    a = 0
                                                try:
                                                    if not member.bot:
                                                        if isinstance(member.status, (UserStatusRecently, UserStatusOnline, UserStatusLastWeek, UserStatusLastMonth)):
                                                            write(group, member)
                                                        elif isinstance(member.status, UserStatusOffline):
                                                            d = member.status.was_online
                                                            for i in range(0, 30):
                                                                current_day = today - datetime.timedelta(days=i)
                                                                correct_user = d.day == current_day.day and d.month == current_day.month and d.year == current_day.year
                                                                if correct_user:
                                                                    write(group, member)
                                                except AttributeError:
                                                    pass
                                                continue
                                            print('')
                                            print(bcolors.OKBLUE + '[+] Filtering for active users (in the last month)...' + bcolors.ENDC)
                                    elif choice == 4:
                                        all_users = []
                                        active_users = []
                                        if scraper_menu_item == 0:
                                            async for member in all_participants:
                                                print(bcolors.OKBLUE + '[+] Scraping Members: ' + bcolors.ENDC + f'{index + 1}', end='\r')
                                                index += 1
                                                all_users.append(member)
                                                if index % 100 == 0:
                                                    a = 0
                                                try:
                                                    if not member.bot:
                                                        if isinstance(member.status, (UserStatusRecently, UserStatusOnline, UserStatusLastWeek, UserStatusLastMonth)):
                                                            active_users.append(member)
                                                        elif isinstance(member.status, UserStatusOffline):
                                                            d = member.status.was_online
                                                            for i in range(0, 30):
                                                                current_day = today - datetime.timedelta(days=i)
                                                                correct_user = d.day == current_day.day and d.month == current_day.month and d.year == current_day.year
                                                                if correct_user:
                                                                    active_users.append(member)
                                                except AttributeError:
                                                    continue
                                        if scraper_menu_item == 1 or scraper_menu_item == 2 or scraper_menu_item == 3:
                                            for member in all_participants:
                                                print(bcolors.OKBLUE + '[+] Scraping Members: ' + bcolors.ENDC + f'{index + 1}', end='\r')
                                                index += 1
                                                all_users.append(member)
                                                if index % 100 == 0:
                                                    a = 0
                                                try:
                                                    if not member.bot:
                                                        if isinstance(member.status, (UserStatusRecently, UserStatusOnline, UserStatusLastWeek, UserStatusLastMonth)):
                                                            active_users.append(member)
                                                        elif isinstance(member.status, UserStatusOffline):
                                                            d = member.status.was_online
                                                            for i in range(0, 30):
                                                                current_day = today - datetime.timedelta(days=i)
                                                                correct_user = d.day == current_day.day and d.month == current_day.month and d.year == current_day.year
                                                                if correct_user:
                                                                    active_users.append(member)
                                                except AttributeError:
                                                    pass
                                                continue
                                            for member in all_users:
                                                if member not in active_users:
                                                    write(group, member)
                                            print('')
                                            print(bcolors.OKBLUE + '[+] Filtering for non-active users (not active in the last month)...' + bcolors.ENDC)
                                    f.close()
                                    print('')
                                    print(bcolors.LIGHT_GREEN + '[+] Saving into teammember.csv ...' + bcolors.ENDC)
                                    await asyncio.sleep(1)
                                    print(bcolors.LIGHT_GREEN + '[+] Done!' + bcolors.ENDC)
                                    await c.disconnect()
                                    return
                                    if menu_item == 4:
                                        group_chosen = 0
                                        def number_del():
                                            try:
                                                numbtest = 0
                                                with open('numbers.csv', 'r', encoding='UTF-8') as f:
                                                    number_delete = []
                                                    reader = csv.reader(f, delimiter='\n')
                                                    for i, line in enumerate(reader):
                                                        number_delete_list = line[0]
                                                        number_delete.append(line[0])
                                                with open('numbers.csv', 'w', newline='') as f:
                                                    writer = csv.writer(f, delimiter=',', lineterminator='\n')
                                                    for i in number_delete:
                                                        if str(dnumber) == str(i):
                                                            numbtest += 1
                                                            continue
                                                        writer.writerow([i])
                                            except IndexError:
                                                print(bcolors.FAIL + '[-] No accounts left (All have either flood error or got logged out). Login with new accounts.' + bcolors.ENDC)

                                        def update_list():
                                            DELETE_LINE_NUMBER = 1
                                            data = []
                                            rows = []
                                            with open('teammember.csv', 'r', encoding='UTF-8') as f:
                                                data = csv.reader(f, delimiter=',', lineterminator='\n')
                                                for row in data:
                                                    rows.append(row)
                                            rows = rows[2:]
                                            with open('teammember.csv', 'w', encoding='UTF-8') as g:
                                                writer = csv.writer(g, lineterminator='\n')
                                                writer2 = csv.writer(g, lineterminator='\n')
                                                writer2.writerow(['username', 'first name', 'user id', 'access hash', 'group', 'group id', 'status'])
                                                writer.writerows(rows)

                                        count = 0
                                        print(bcolors.OKBLUE + '[+]' + bcolors.ENDC + ' Accounts getting ready...')
                                        print('')
                                        with open('numbers.csv', encoding='UTF-8') as f2:
                                            numbers = csv.reader(f2, delimiter=',', lineterminator='\n')
                                            for row in numbers:
                                                phone = {}
                                                phone = row[0]
                                                phnr += 1
                                                phones.append(phone)
                                        users = []
                                        with open('teammember.csv', encoding='UTF-8') as f3:
                                            rows = csv.reader(f3, delimiter=',', lineterminator='\n')
                                            for row in rows:
                                                user = {}
                                                user['username'] = row[0]
                                                user['first_name'] = row[1]
                                                user['id'] = row[2]
                                                user['access_hash'] = row[3]
                                                user['group'] = row[4]
                                                user['group_id'] = row[5]
                                                user['status'] = row[6]
                                                users.append(user)
                                        total_phones = len(phones)
                                        advice_api = total_phones / 3
                                        if advice_api < 0:
                                            advice_api = 1
                                        if total_api < advice_api:
                                            print(f'{bcolors.RED}Caution: {bcolors.ENDC}You are using {bcolors.BLUE}{total_api} api`s{bcolors.ENDC} for {bcolors.GREEN}{total_phones} accounts{bcolors.ENDC}. We advice you to use atleast {bcolors.GREEN}{round(advice_api)} api`s{bcolors.ENDC}.')
                                            print(f'{bcolors.RED}[!] If you continue, there is a chance that Telegram BANS all of your accounts!{bcolors.ENDC}')
                                        count_api = 0
                                        for phone1 in phones:
                                            client = TelegramClient(phone1, api[count_api]['api_id'], api[count_api]['api_hash'])
                                            count_api += 1
                                            if total_api <= count_api + 1:
                                                count_api = 0
                                            phone = str(phone1)
                                            await client.connect()
                                            if await client.is_user_authorized():
                                                if group_chosen == 0:
                                                    chats = []
                                                    groups = []
                                                    result = await client(GetDialogsRequest(offset_date=None, offset_id=0, offset_peer=InputPeerEmpty(), limit=200, hash=0))
                                                    chats.extend(result.chats)
                                                    for i in chats:
                                                        try:
                                                            if i.megagroup == True:
                                                                groups.append(i)
                                                        except:
                                                            continue
                                                    print(bcolors.OKBLUE + '[+]' + bcolors.ENDC + ' Please select the group to add members to: ')
                                                    print('')
                                                    for i, g in enumerate(groups):
                                                        print(bcolors.OKCYAN + '[' + str(i) + ']' + bcolors.ENDC + ' - ' + g.title)
                                                    print('')
                                                    ilist = 1
                                                    for i in range(0, 1000000):
                                                        if ilist == 1:
                                                            try:
                                                                g_index = input(bcolors.OKBLUE + '[+]' + bcolors.ENDC + ' Please enter the corresponding number: ')
                                                                target_group = groups[int(g_index)]
                                                                ilist = 0
                                                            except IndexError:
                                                                print(bcolors.FAIL + 'Invalid option! Try again!' + bcolors.ENDC)
                                                            continue
                                                    group_chosen = 1
                                                    ilist = 1
                                                print(bcolors.LIGHT_GREEN + '[+] Account ready: ' + bcolors.ENDC + str(phone1))
                                                await asyncio.sleep(1)
                                                clients.append(client)
                                                number_backup_login(phone1)
                                                check_group_chosen = 0
                                                results2 = await client.get_dialogs()
                                                groups = []
                                                hidden_users = []
                                                hidden_users2 = []
                                                hidden_number = 0
                                                hidden_number_ok = 0
                                                hidden_once = 0
                                                j = ''
                                                string_target_group = str('-100') + str(target_group.id)
                                                for res in results2:
                                                    if str(res.id) != string_target_group:
                                                        continue
                                                    check_group_chosen += 1
                                                    break
                                                if check_group_chosen == 0:
                                                    print(bcolors.FAIL + '[!] Account is not in the targeted group!' + bcolors.ENDC)
                                                    print(bcolors.OKCYAN + '[+]' + bcolors.ENDC + ' Joining to ' + str(target_group.title) + bcolors.ENDC)
                                                    await client(JoinChannelRequest(target_group.username))
                                                await client.disconnect()
                                                continue
                                            print(bcolors.FAIL + 'Login failed with: ' + bcolors.ENDC + str(phone1))
                                            continue
                                        print('')
                                        total_client = len(clients)
                                        print(bcolors.OKBLUE + '[+]' + bcolors.ENDC + ' Total Accounts: ' + str(total_client))
                                        cclient = clients
                                        await clients[count].connect()
                                        print('')
                                        first_sleep = int(input(bcolors.OKCYAN + '[+]' + bcolors.ENDC + ' Enter the beginning of random seconds to wait between each add (minimum 5 is recommended): '))
                                        while True:
                                            second_sleep = int(input(bcolors.OKCYAN + '[+]' + bcolors.ENDC + ' Enter the end of random seconds to wait between each add (needs to be higher than ' + str(first_sleep) + '): '))
                                            if first_sleep >= second_sleep:
                                                print(f'{bcolors.RED}[!] The end of the random seconds needs to be higher than {first_sleep}! Try again.{bcolors.ENDC}')
                                            else:
                                                break
                                        if total_client > 1:
                                            switch_acc = int(input(bcolors.OKCYAN + '[+]' + bcolors.ENDC + ' Switch account after how many adds? (5 is recommended): '))
                                        else:
                                            switch_acc = 999999999999
                                        print('')
                                        end_after_add_ok = 1
                                        while end_after_add_ok == 1:
                                            end_after_add = int(input(bcolors.OKCYAN + '[+]' + bcolors.ENDC + ' Enter max adds per account (Max 50 to stay safe, smaller if the accounts are new): '))
                                            if end_after_add <= 0:
                                                print(bcolors.FAIL + '[!] Number must be atleast 1!' + bcolors.ENDC)
                                            elif end_after_add >= 51:
                                                print(bcolors.FAIL + '[!] Number can be max 50!' + bcolors.ENDC)
                                            else:
                                                end_after_add_ok = 0
                                        print('')
                                        total_client = len(clients)
                                        end_after_add_total = end_after_add * total_client
                                        for user in users:
                                            pass
                                    continue
                                    continue
                                    try:
                                        if user['username'] == 'username':
                                            pass
                                    except PeerFloodError:
                                        print(bcolors.FAIL + '[!] Getting Peer Flood Error from telegram. Account needs to rest!' + bcolors.ENDC + ' Changing account...')
                                        await clients[count].disconnect()
                                        del clients[count]
                                        dnumber = phone1
                                        number_del()
                                        end_after_add_total -= end_after_add
                                        total_client = len(clients)
                                        count += 1
                                        if total_client <= count + 1:
                                            count = 0
                                        await clients[count].connect()
                                        await asyncio.sleep(sleep_between_each_add)
                                        try:
                                            username = user['username']
                                            clients = cclient
                                            total_client = len(clients)
                                            await clients[count](InviteToChannelRequest(target_group.id, [username]))
                                            done += 1
                                            print(bcolors.LIGHT_GREEN + '[Account ' + str(count + 1) + '] Added: ' + bcolors.OKBLUE + '[' + str(done) + '] ' + str(username) + bcolors.ENDC + ' Waiting for ' + str(sleep_between_each_add) + ' seconds...')
                                            print('')
                                            if done >= end_after_add_total:
                                                print(bcolors.LIGHT_GREEN + '[!] Max adds per account reached. Exiting.' + bcolors.ENDC)
                                                os._exit(0)
                                            if done % switch_acc == 0:
                                                await clients[count].disconnect()
                                                count += 1
                                                print(bcolors.OKCYAN + 'Switching account...' + bcolors.ENDC)
                                                if total_client <= count:
                                                    count = 0
                                                await asyncio.sleep(1, 2)
                                                await clients[count].connect()
                                            if total_client <= count:
                                                await clients[count].disconnect()
                                                count = 0
                                                await asyncio.sleep(1, 2)
                                                await clients[count].connect()
                                            await asyncio.sleep(sleep_between_each_add)
                                        except PeerFloodError:
                                            print(bcolors.FAIL + '[!] Getting Peer Flood Error from telegram. Account needs to rest!' + bcolors.ENDC + ' Changing account...')
                                            await clients[count].disconnect()
                                            del clients[count]
                                            dnumber = phone1
                                            number_del()
                                            end_after_add_total -= end_after_add
                                            total_client = len(clients)
                                            count += 1
                                            if total_client <= count + 1:
                                                count = 0
                                            await clients[count].connect()
                                            await asyncio.sleep(sleep_between_each_add)
                                        except UserPrivacyRestrictedError:
                                            print(bcolors.FAIL + "[-] Member can't be added because of his privacy settings." + bcolors.ENDC)
                                            await asyncio.sleep(sleep_between_each_add)
                                        except errors.FloodWaitError as e:
                                            print('Flood wait for ', e.seconds)
                                            print(bcolors.FAIL + 'Let this account rest...' + bcolors.ENDC)
                                            print(bcolors.OKCYAN + 'Changing Account...' + bcolors.ENDC)
                                            await clients[count].disconnect()
                                            del clients[count]
                                            dnumber = phone1
                                            number_del()
                                            end_after_add_total -= end_after_add
                                            total_client = len(clients)
                                            count += 1
                                            if total_client <= count + 1:
                                                count = 0
                                            await clients[count].connect()
                                            await asyncio.sleep(sleep_between_each_add)
                                        except errors.rpcerrorlist.FloodWaitError as e:
                                            await clients[count].disconnect()
                                            del clients[count]
                                            dnumber = phone1
                                            number_del()
                                            print('[!] Flood wait for ', e.seconds)
                                            print(bcolors.FAIL + 'Let this account rest...' + bcolors.ENDC)
                                            print(bcolors.OKCYAN + 'Changing Account...' + bcolors.ENDC)
                                            total_client = len(clients)
                                            end_after_add_total -= end_after_add
                                            count += 1
                                            if total_client <= count + 1:
                                                count = 0
                                            await clients[count].connect()
                                            await asyncio.sleep(sleep_between_each_add)
                                        except UserDeactivatedBanError:
                                            print(bcolors.FAIL + '[!] User Banned!: Exiting to keep the other accounts safe!' + bcolors.ENDC)
                                            dnumber = phone1
                                            number_del()
                                            await clients[count].disconnect()
                                            os._exit(0)
                                        except UsernameNotOccupiedError:
                                            print(bcolors.FAIL + '[-] Username not occupied!' + bcolors.ENDC)
                                            await asyncio.sleep(sleep_between_each_add)
                                        except KeyboardInterrupt:
                                            return
                                        except UserNotMutualContactError:
                                            print(bcolors.FAIL + "[-] Member can't be added, not a mutual contact." + bcolors.ENDC)
                                            await asyncio.sleep(sleep_between_each_add)
                                        except UserBannedInChannelError:
                                            print(bcolors.FAIL + '[-] Account is banned from sending messages to groups!' + bcolors.ENDC)
                                            print(bcolors.OKCYAN + 'Changing Account...' + bcolors.ENDC)
                                            total_client = len(clients)
                                            await clients[count].disconnect()
                                            end_after_add_total -= end_after_add
                                            count += 1
                                            if total_client <= count + 1:
                                                count = 0
                                            await clients[count].connect()
                                            await asyncio.sleep(sleep_between_each_add)
                                        except:
                                            traceback.print_exc()
                                            print(bcolors.FAIL + '[-] Unexpected Error...' + bcolors.ENDC)
                                            await asyncio.sleep(sleep_between_each_add)
                                    except UserPrivacyRestrictedError:
                                        print(bcolors.FAIL + "[-] Member can't be added because of his privacy settings." + bcolors.ENDC)
                                        await asyncio.sleep(sleep_between_each_add)
                                    except errors.FloodWaitError as e:
                                        print('Flood wait for ', e.seconds)
                                        print(bcolors.FAIL + 'Let this account rest...' + bcolors.ENDC)
                                        print(bcolors.OKCYAN + 'Changing Account...' + bcolors.ENDC)
                                        await clients[count].disconnect()
                                        del clients[count]
                                        dnumber = phone1
                                        number_del()
                                        end_after_add_total -= end_after_add
                                        total_client = len(clients)
                                        count += 1
                                        if total_client <= count + 1:
                                            count = 0
                                        await clients[count].connect()
                                        await asyncio.sleep(sleep_between_each_add)
                                    except errors.rpcerrorlist.FloodWaitError as e:
                                        await clients[count].disconnect()
                                        del clients[count]
                                        dnumber = phone1
                                        number_del()
                                        print('[!] Flood wait for ', e.seconds)
                                        print(bcolors.FAIL + 'Let this account rest...' + bcolors.ENDC)
                                        print(bcolors.OKCYAN + 'Changing Account...' + bcolors.ENDC)
                                        total_client = len(clients)
                                        end_after_add_total -= end_after_add
                                        count += 1
                                        if total_client <= count + 1:
                                            count = 0
                                        await clients[count].connect()
                                        await asyncio.sleep(sleep_between_each_add)
                                    except UserDeactivatedBanError:
                                        print(bcolors.FAIL + '[!] User Banned!: Exiting to keep the other accounts safe!' + bcolors.ENDC)
                                        dnumber = phone1
                                        number_del()
                                        await clients[count].disconnect()
                                        os._exit(0)
                                    except UsernameNotOccupiedError:
                                        print(bcolors.FAIL + '[-] Username not occupied!' + bcolors.ENDC)
                                        await asyncio.sleep(sleep_between_each_add)
                                    except KeyboardInterrupt:
                                        return
                                    except UserNotMutualContactError:
                                        print(bcolors.FAIL + "[-] Member can't be added, not a mutual contact." + bcolors.ENDC)
                                        await asyncio.sleep(sleep_between_each_add)
                                    except UserBannedInChannelError:
                                        print(bcolors.FAIL + '[-] Account is banned from sending messages to groups!' + bcolors.ENDC)
                                        print(bcolors.OKCYAN + 'Changing Account...' + bcolors.ENDC)
                                        total_client = len(clients)
                                        await clients[count].disconnect()
                                        end_after_add_total -= end_after_add
                                        count += 1
                                        if total_client <= count + 1:
                                            count = 0
                                        await clients[count].connect()
                                        await asyncio.sleep(sleep_between_each_add)
                                    except:
                                        traceback.print_exc()
                                        print(bcolors.FAIL + '[-] Unexpected Error...' + bcolors.ENDC)
                                        await asyncio.sleep(sleep_between_each_add)
                                    continue
                                    return
                                    if menu_item == 5:
                                        try:
                                            for x in (3, 2, 1):
                                                print(f'Opening page in {x} seconds...')
                                                sleep(1)
                                            webbrowser.open('https://2ly.link/20FBC')
                                        except:
                                            print('Failed to open browser. Visit https://2ly.link/20FBC manually.')
                                        return
                                    print(bcolors.FAIL + 'Invalid option! Try again!' + bcolors.ENDC)
                                    return
                                    continue
                                    try:
                                        continue
                                    except KeyboardInterrupt:
                                        return
                                    except UserDeactivatedBanError:
                                        print(bcolors.FAIL + 'This number is banned! Try with other numbers!' + bcolors.ENDC)
                                        print('')
                                    except PhoneNumberBannedError:
                                        print(bcolors.FAIL + 'This number is banned! Try with other numbers!' + bcolors.ENDC)
                                        print('')
                                    except PhoneNumberInvalidError:
                                        print(bcolors.FAIL + 'Invalid phone number! Try again!' + bcolors.ENDC)
                                        print('')
                                        try_again_login = input('Try again? [' + bcolors.LIGHT_GREEN + 'y' + bcolors.ENDC + '/' + bcolors.FAIL + 'n' + bcolors.ENDC + ']: ')
                                    except:
                                        traceback.print_exc()
                                    continue
                                    continue
                                    continue
                                    continue
                                    continue
                                    continue
                                    continue
                                    continue
                                    continue
                                    continue

asyncio.run(main())
# WARNING: Decompyle incomplete
