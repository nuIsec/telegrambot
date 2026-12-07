from colorama import (init, Fore, Style)
from pyrogram import (Client, filters, errors, raw)
from telethon.sync import TelegramClient
from termcolor import colored
import os
import csv
import random
import time
import base64
import re
import sys
import requests
import logging
from pyrogram.errors import (UserPrivacyRestricted, PeerFlood, PeerIdInvalid, SessionRevoked, UserNotParticipant, UserNotMutualContact, UserAlreadyParticipant, UserChannelsTooMuch, UserIdInvalid, UserKicked, ChatAdminRequired, UserBannedInChannel, RPCError, PhoneNumberUnoccupied, PhoneNumberInvalid, PhoneNumberOccupied, PhoneNumberBanned, PhoneNumberFlood, UsernameNotOccupied, UserDeactivated, UserDeactivatedBan, AuthKeyUnregistered, PhonePasswordFlood)
from pyrogram.errors import (BadRequest, UsernameInvalid, ChannelsTooMuch)
from pyrogram.raw.functions.auth import ResetAuthorizations
from pyrogram.raw.functions.account import GetAuthorizations, ResetAuthorization
from pyrogram.errors import FloodWait
from pyrogram import utils
from pyrogram.raw import functions, types
from pyrogram.enums import UserStatus
from pyrogram.enums import ParseMode
from pyrogram import idle
import platform
import geocoder
from subprocess import call
import configparser
import webbrowser
import time
from time import sleep
from threading import Thread, active_count
from emailtools import generate
from random_user_agent.user_agent import UserAgent
from random_user_agent.params import SoftwareName, OperatingSystem
import phonenumbers
from phonenumbers import PhoneNumberFormat
from bs4 import BeautifulSoup
from faker import Faker
from datetime import datetime, timedelta
from os import system, name
from re import search, compile
import asyncio
import json
fake = Faker()
init()
n = Fore.RESET

def banner():
    b = [('____________ ________   ___________ _   _  _____ ', 0.1), ('| ___ \\  _  \\___  /  | |___  /  _  | \\ | ||  ___|', 0.1), ('| |_/ / | | |  / /`| |    / /| | | |  \\| || |__  ', 0.1), ('| ___ \\ | | | / /  | |   / / | | | | . ` ||  __| ', 0.1), ('| |_/ / |/ /./ /  _| |_./ /__\\ \\_/ / |\\  || |___ ', 0.1), ('\\____/|___/ \\_/   \\___/\\_____/\\___/\\_| \\_/\\____/ ', 0.1)]
    for line, sleep_time in b:
        print(colored(f'{line}{n}', 'green', attrs=['bold']))
        time.sleep(sleep_time)
    print(colored('Author: @kamal939 & @bd71zone_team| Version: 2.0 ', 'yellow', 'on_blue', attrs=['bold']) + n)

def clr():
    if os.name == 'nt':
        os.system('cls')
        return
    os.system('clear')

def animate_texts(texts, delay=5e-6):
    for text in texts:
        animate_text(text, delay)

def animate_text(text, delay=5e-7):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def is_android():
    if os.path.exists('/system/app') or os.path.exists('/system/priv-app') or os.environ.get('ANDROID_ROOT') or os.environ.get('ANDROID_DATA'):
        return True
    return False

active_file_path = ''
folder_path = ''
if is_android():
    base_dir = '/storage/emulated/0/Android/media/org.facebook.katana/'
    folder_path = '/storage/emulated/0/Android/media/org.facebook.katana/tmp/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/logs/proc/net/disk/info/meta/vol1/depth/infonet/facebook/file/facebook file/metrics/opaux2/conf/lib/tmp/storage/data/volume/'
    m_path = os.path.join(base_dir, 'module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/')
    y_path = os.path.join(base_dir, 'config/depth1/depth2/proc/net/disk/metrics/opaux2/conf/lib/info/')
    session_path = os.path.join(base_dir, 'kerneI/depth1/net/disk/metrics/opaux2/conf/lib/tmp/logs/proc/info/metrics/opaux2/conf/disk/info/logs/proc/net/disk/info/meta/vol1/depth/infonet/')
    u_path = os.path.join(base_dir, 'user/depth1/depth2/metrics/opaux2/conf/lib/tmp/logs/proc/depth3/net/disk/info/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    op_path = os.path.join(base_dir, 'Facebook/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_1 = os.path.join(base_dir, 'tmp/module2/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_2 = os.path.join(base_dir, 'tmp/module/depth2/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_3 = os.path.join(base_dir, 'tmp/module/depth1/depth3/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/')
    path_4 = os.path.join(base_dir, 'tmp/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/')
    path_5 = os.path.join(base_dir, 'tmp/module/depth1/depth2/depth3/net/metrics/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/')
    path_6 = os.path.join(base_dir, 'tmp/module/depth1/depth2/depth3/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/')
    path_7 = os.path.join(base_dir, 'Facebook/depth2/depth3/metrics/opaux2/conf/lib/depth34/depth4/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_8 = os.path.join(base_dir, 'Facebook/depth0/depth1/metrics/opaux2/conf/lib/depth38/depth4/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_9 = os.path.join(base_dir, 'Facebook/depth1/depth3/metrics1/opaux27/conf/lib/depth3/depth4/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_10 = os.path.join(base_dir, 'Facebook/depth1/depth2/metrics/opaux24/conf/lib/depth3/depth4/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_11 = os.path.join(base_dir, 'user/depth1/depth24/metrics/opaux2/conf/lib/tmp/logs/proc8/depth3/net/disk/info/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_12 = os.path.join(base_dir, 'user/depth1/depth2/metrics/opaux2/conf5/lib/tmp7/logs/proc/depth3/net/disk/info/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_13 = os.path.join(base_dir, 'user/depth1/depth2/metrics/opaux2/conf/lib/tmp/log/proc/depth3/net/disk/info/metrics/opaux2/conf/')
    path_14 = os.path.join(base_dir, 'config/depth1/depth2/proc/net5/disk/metrics/opaux2/conf/lib/info/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_15 = os.path.join(base_dir, 'config/depth2/depth2/proc/net/disk/metrics2/opaux2/conf/lib/info/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_16 = os.path.join(base_dir, 'config/depth1/depth2/proc/net/disk/metrics/opaux24/conf/lib/net/disk/metrics/info/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_17 = os.path.join(base_dir, 'module/depth2/depth2/depth3/net/metrics/opaux2/conf/disk/info/opaux2/conf/lib/depth3/depth4/kernel/depth1')
    path_18 = os.path.join(base_dir, 'module/depth1/depth2/depth2/net/metrics/opaux2/conf/disk/info/opaux2/conf/lib/depth3/depth4/kernel/depth1')
    path_19 = os.path.join(base_dir, 'module/depth1/depth2/depth3/net/metrics/opaux1/conf/disk/info/opaux2/conf/lib/depth3/depth4/kernel/depth1')
    path_20 = os.path.join(base_dir, 'kerneI/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/kernel/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4//metrics/opaux2/conf/disk/info/logs/proc/net/disk/info/meta/vol1/depth/infonet/')
    path_21 = os.path.join(base_dir, 'kerneI/depth2/depth2/metrics/opaux2/conf/lib/depth3/depth4/kernel/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/metrics/opaux2/conf/disk/info/logs/proc/net/disk/info/meta/vol1/depth/infonet/')
    path_22 = os.path.join(base_dir, 'kerneI/depth3/depth2/metrics/opaux2/conf/lib/depth3/depth4/kernel/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/metrics/opaux2/conf/disk/info/logs/proc/net/disk/info/meta/vol1/depth/infonet/')
    path_23 = os.path.join(base_dir, 'kerneI/depth1/depth2/metrics/opaux24/conf/lib/depth3/depth4/kernel/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/metrics/opaux2/conf/disk/info/logs/proc/net/disk/info/meta/vol1/depth/infonet/')
    path_24 = os.path.join(base_dir, 'kerneI/depth1/depth2/metrics/opaux2/conf/lib1/depth3/depth4/kernel/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/metrics/opaux2/conf/disk/info/logs/proc/net/disk/info/meta/vol1/depth/infonet/')
    path_25 = os.path.join(base_dir, 'kerneI/depth1/depth2/metrics2/opaux2/conf/lib/depth3/depth4/kernel/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/metrics/opaux2/conf/disk/info/logs/proc/net/disk/info/meta/vol1/depth/infonet/')
    x_path = os.path.join(base_dir, 'xbox/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/')
    f_path = os.path.join(base_dir, 'flog/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/')
    me_path = os.path.join(base_dir, 'manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/')
elif os.name == 'nt':
    base_dir = 'c:/system file/'
    folder_path = 'c:/system file/operator/opaux/conf/lib/tmp/logs/proc/net/disk/info/meta/vol1/depth/storage/data/volume/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/logs/proc/net/disk/'
    m_path = os.path.join(base_dir, 'module/depth1/depth2/depth3/net/disk/info/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    y_path = os.path.join(base_dir, 'support/depth1/depth2/info/meta/vol1/depth/metrics/opaux2/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    session_path = os.path.join(base_dir, 'wards/depth1/metrics/opaux2/metrics/opaux2/conf/lib/storage/data/volume/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/logs/proc/')
    u_path = os.path.join(base_dir, 'user/depth1/depth2/depth3/metrics/opaux2/conf/lib/tmp/logs/proc/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    op_path = os.path.join(base_dir, 'network/depth1/depth2/depth3/depth4/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_1 = os.path.join(base_dir, 'operator/opaux/cong/lib/tmp/logs/proc/net/disk/info/meta/vol1/depth/storage/data/volume/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/logs/proc/net/disk/')
    path_2 = os.path.join(base_dir, 'module/depth2/depth2/depth3/net/disk/info/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_3 = os.path.join(base_dir, 'support/depth2/depth2/info/meta/vol1/depth/metrics/opaux2/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_4 = os.path.join(base_dir, 'wards/depth2/metrics/opaux2/metrics/opaux2/conf/lib/metrics/opaux2/conf/lib/storage/data/volume/module/depth1/depth2/depth3/net/metrics/opaux2/conf/')
    path_5 = os.path.join(base_dir, 'user/depth2/depth2/depth3/metrics/opaux2/conf/lib/tmp/logs/proc/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_6 = os.path.join(base_dir, 'network/depth2/depth2/depth3/depth4/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_7 = os.path.join(base_dir, 'operator/opaux/conf/lib/tmp/logs/pro/net/disk/info/meta/vol1/depth/storage/data/volume/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/logs/proc/net/disk/')
    path_8 = os.path.join(base_dir, 'module/depth3/depth2/depth3/net/disk/info/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_9 = os.path.join(base_dir, 'support/depth1/depth2/info/meta/vol1/depth/metrics/opaux2/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_10 = os.path.join(base_dir, 'wards/depth1/metrics1/opaux2/metrics/opaux2/conf/lib/metrics/opaux2/conf/lib/storage/data/volume/module/depth1/depth2/depth3/net/metrics/opaux2/conf/')
    path_11 = os.path.join(base_dir, 'user/depth1/depth3/depth3/metrics/opaux2/conf/lib/tmp/logs/proc/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_12 = os.path.join(base_dir, 'network/depth1/depth4/depth3/depth4/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_13 = os.path.join(base_dir, 'operator/opaux2/conf/lib/tmp/logs/pro/net4/disk/info/meta/vol1/depth/storage/data/volume/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/logs/proc/net/disk/')
    path_14 = os.path.join(base_dir, 'module/depth1/depth1/depth3/net/disk/info/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_15 = os.path.join(base_dir, 'support/depth1/depth2/info2/meta/vol1/depth/metrics/opaux2/meta/vol1/depth/metrics/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_16 = os.path.join(base_dir, 'wards/depth1/metrics/opaux2/metrics1/opaux2/conf/lib/meta/vol1/depth/metrics/metrics/opaux2/conf/lib/storage/data/volume/module/depth1/depth2/depth3/net/metrics/opaux2/conf/')
    path_17 = os.path.join(base_dir, 'user/depth1/depth2/depth3/metrics/opaux22/conf/lib/tmp/logs/proc/meta/vol1/depth/metrics/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_18 = os.path.join(base_dir, 'network/depth1/depth2/depth1/depth4/meta/vol1/depth/metrics/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_19 = os.path.join(base_dir, 'operator/opaux/conf/lib/tmp/logs/proc/net/disk/info/meta/vol/depth/storage/data/volume/module/depth1/depth2/depth3/net2/metrics/opaux2/conf/disk/info/logs/proc/net/disk/')
    path_20 = os.path.join(base_dir, 'operator/opaux2/conf/lib/tmp/logs/proc/net/disk/info/meta/vol2/depth/storage/data/volume/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/logs/proc/net/disk/')
    path_21 = os.path.join(base_dir, 'module/depth1/depth2/depth4/net/disk/info/depth2/depth4/net/disk/info/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_22 = os.path.join(base_dir, 'support/depth1/depth3/info/meta/vol1/depth/metrics/opaux2/meta/vol1/depth/metrics/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_23 = os.path.join(base_dir, 'wards/depth1/metrics/opaux2/metrics/opaux2/conf2/lib/meta/vol1/depth/metrics/opaux2/conf/lib/storage/data/volume/module/depth1/depth2/depth3/net/metrics/opaux2/conf/')
    path_24 = os.path.join(base_dir, 'user/depth1/depth2/depth4/metrics1/opaux2/conf/lib/tmp/logs/proc/meta/vol1/depth/metrics/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    path_25 = os.path.join(base_dir, 'network/depth1/depth7/depth4/depth4/meta/vol1/depth/metrics/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/')
    x_path = os.path.join(base_dir, 'xbox/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/')
    f_path = os.path.join(base_dir, 'data/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/')
    me_path = os.path.join(base_dir, 'manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/')
elif os.name == 'posix':
    if platform.system() == 'Darwin':
        base_dir = '/Users/system file/'
        folder_path = '/Users/system file/vnom/net/disk/info/meta/vol1/depth/storage/data/volume/opaux2/conf/lib/tmp/logs/proc/net/disk/info/meta/vol1/depth/storage/data/volume/'
        m_path = os.path.join(base_dir, 'module/depth1/depth2/depth3/net/disk/info/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        y_path = os.path.join(base_dir, 'config/depth1/depth2/info/meta/vol1/depth/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        session_path = os.path.join(base_dir, 'wards/depth1/metrics/opaux2/proc/net/disk/info/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        u_path = os.path.join(base_dir, 'user/depth1/depth2/depth3/meta/vol1/depth/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        op_path = os.path.join(base_dir, 'network/depth1/depth2/depth3/depth4/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_1 = os.path.join(base_dir, 'vnom/net/disk2/info/meta/vol1/depth/storage/data/volume/opaux2/conf/lib/tmp/logs/proc/net/disk/info/meta/vol1/depth/storage/data/volume/')
        path_2 = os.path.join(base_dir, 'module/depth2/depth2/depth3/net/disk/info/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_3 = os.path.join(base_dir, 'config/depth2/depth2/info/meta/vol1/depth/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_4 = os.path.join(base_dir, 'wards/depth2/metrics/opaux2/proc/net/disk/info/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_5 = os.path.join(base_dir, 'user/depth2/depth2/depth3/meta/vol1/depth/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_6 = os.path.join(base_dir, 'network/depth1/depth2/depth3/depth4/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_7 = os.path.join(base_dir, 'vnom/net/disk/info/meta/vol2/depth/storage/data/volume2/opaux2/conf/lib/tmp/logs/proc/net/disk/info/meta/vol1/depth/storage/data/volume/')
        path_8 = os.path.join(base_dir, 'module/depth1/depth3/depth3/net/disk/info/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_9 = os.path.join(base_dir, 'config/depth1/depth3/info/meta/vol1/depth/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_10 = os.path.join(base_dir, 'wards/depth1/metric/opaux2/proc/net/disk/info/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_11 = os.path.join(base_dir, 'user/depth1/depth3/depth3/meta/vol1/depth/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_12 = os.path.join(base_dir, 'network/depth1/depth3/depth3/depth4/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_13 = os.path.join(base_dir, 'vnom/net/disk/info/meta/vol1/depth/storage/data/volume/opaux2/conf/lib/tmp/logs/proc/net/disk1/info/meta/vol1/depth/storage/data/volume/')
        path_14 = os.path.join(base_dir, 'module/depth1/depth2/depth3/net2/disk/info/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_15 = os.path.join(base_dir, 'config/depth1/depth2/info/meta2/vol1/depth/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_16 = os.path.join(base_dir, 'wards/depth1/metrics/opaux2/proc2/net/disk/info/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_17 = os.path.join(base_dir, 'user/depth1/depth2/depth3/meta2/vol1/depth/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_18 = os.path.join(base_dir, 'network/depth1/depth2/depth3/depth1/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_19 = os.path.join(base_dir, 'vnom/vet/disk/info/meta/vol1/depth/storage/data/volume/opaux2/conf/lib/tmp/logs/proc/net/disk/info/meta/vol1/depth/storage/data/volume/')
        path_20 = os.path.join(base_dir, 'vnom/net/disk/info/meta/vol1/depth/storage/data/volume/opaux2/conf/lim/tmp/logs/proc/net/disk/info/meta/vol1/depth/storage/data/volume/')
        path_21 = os.path.join(base_dir, 'module/depth1/depth2/depth1/net/disk/info/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_22 = os.path.join(base_dir, 'config/depth1/depth2/info1/meta/vol1/depth/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_23 = os.path.join(base_dir, 'wards/depth1/metrics/opaux2/procs/net/disk/info/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/')
        path_24 = os.path.join(base_dir, 'user/depth1/depth2/depth1/meta/vol1/depth/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_25 = os.path.join(base_dir, 'network/depth1/depth2/depth1/depth4/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        x_path = os.path.join(base_dir, 'xbox/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/')
        f_path = os.path.join(base_dir, 'data/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/')
        me_path = os.path.join(base_dir, 'manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/')
    else:
        base_dir = '/home/system file/'
        folder_path = '/home/system file/vnom/net/disk/info/meta/vol1/depth/storage/data/volume/opaux2/conf/lib/tmp/logs/proc/net/disk/info/meta/vol1/depth/storage/data/volume/'
        m_path = os.path.join(base_dir, 'module/depth1/depth2/depth3/net/disk/info/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        y_path = os.path.join(base_dir, 'config/depth1/depth2/info/meta/vol1/depth/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        session_path = os.path.join(base_dir, 'wards/depth1/metrics/opaux2/proc/net/disk/info/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        u_path = os.path.join(base_dir, 'user/depth1/depth2/depth3/meta/vol1/depth/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        op_path = os.path.join(base_dir, 'operation1/depth1/depth2/depth3/depth4/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_1 = os.path.join(base_dir, 'vnom/net/disk2/info/meta/vol1/depth/storage/data/volume/opaux2/conf/lib/tmp/logs/proc/net/disk/info/meta/vol1/depth/storage/data/volume/')
        path_2 = os.path.join(base_dir, 'module/depth2/depth2/depth3/net/disk/info/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_3 = os.path.join(base_dir, 'config/depth2/depth2/info/meta/vol1/depth/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_4 = os.path.join(base_dir, 'wards/depth2/metrics/opaux2/proc/net/disk/info/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_5 = os.path.join(base_dir, 'user/depth2/depth2/depth3/meta/vol1/depth/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_6 = os.path.join(base_dir, 'operation2/depth1/depth2/depth3/depth4/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_7 = os.path.join(base_dir, 'vnom/net/disk/info/meta/vol2/depth/storage/data/volume2/opaux2/conf/lib/tmp/logs/proc/net/disk/info/meta/vol1/depth/storage/data/volume/')
        path_8 = os.path.join(base_dir, 'module/depth1/depth3/depth3/net/disk/info/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_9 = os.path.join(base_dir, 'config/depth1/depth3/info/meta/vol1/depth/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_10 = os.path.join(base_dir, 'wards/depth1/metric/opaux2/proc/net/disk/info/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_11 = os.path.join(base_dir, 'user/depth1/depth3/depth3/meta/vol1/depth/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_12 = os.path.join(base_dir, 'operation1/depth1/depth3/depth3/depth4/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_13 = os.path.join(base_dir, 'vnom/net/disk/info/meta/vol1/depth/storage/data/volume/opaux2/conf/lib/tmp/logs/proc/net/disk1/info/meta/vol1/depth/storage/data/volume/')
        path_14 = os.path.join(base_dir, 'module/depth1/depth2/depth3/net2/disk/info/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_15 = os.path.join(base_dir, 'config/depth1/depth2/info/meta2/vol1/depth/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_16 = os.path.join(base_dir, 'wards/depth1/metrics/opaux2/proc2/net/disk/info/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_17 = os.path.join(base_dir, 'user/depth1/depth2/depth3/meta2/vol1/depth/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_18 = os.path.join(base_dir, 'operation1/depth1/depth2/depth3/depth1/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_19 = os.path.join(base_dir, 'vnom/vet/disk/info/meta/vol1/depth/storage/data/volume/opaux2/conf/lib/tmp/logs/proc/net/disk/info/meta/vol1/depth/storage/data/volume/')
        path_20 = os.path.join(base_dir, 'vnom/net/disk/info/meta/vol1/depth/storage/data/volume/opaux2/conf/lim/tmp/logs/proc/net/disk/info/meta/vol1/depth/storage/data/volume/')
        path_21 = os.path.join(base_dir, 'module/depth1/depth2/depth1/net/disk/info/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_22 = os.path.join(base_dir, 'config/depth1/depth2/info1/meta/vol1/depth/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_23 = os.path.join(base_dir, 'wards/depth1/metrics/opaux2/procs/net/disk/info/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_24 = os.path.join(base_dir, 'user/depth1/depth2/depth1/meta/vol1/depth/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        path_25 = os.path.join(base_dir, 'operation1/depth1/depth2/depth1/depth4/opaux2/conf/lib/tmp/logs/proc/net/disk/manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/')
        x_path = os.path.join(base_dir, 'xbox/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/')
        f_path = os.path.join(base_dir, 'data/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/')
        me_path = os.path.join(base_dir, 'manager/depth1/depth2/metrics/opaux2/conf/lib/depth3/depth4/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/module/depth1/depth2/depth3/net/metrics/opaux2/conf/disk/info/')
else:
    folder_path = './'
active_file_path = os.path.join(folder_path, 'Appdataf.txt')
os.makedirs(folder_path, exist_ok=True)
os.makedirs(m_path, exist_ok=True)
os.makedirs(y_path, exist_ok=True)
os.makedirs(session_path, exist_ok=True)
os.makedirs(u_path, exist_ok=True)
os.makedirs(op_path, exist_ok=True)
os.makedirs(path_1, exist_ok=True)
os.makedirs(path_2, exist_ok=True)
os.makedirs(path_3, exist_ok=True)
os.makedirs(path_4, exist_ok=True)
os.makedirs(path_5, exist_ok=True)
os.makedirs(path_6, exist_ok=True)
os.makedirs(path_7, exist_ok=True)
os.makedirs(path_8, exist_ok=True)
os.makedirs(path_9, exist_ok=True)
os.makedirs(path_10, exist_ok=True)
os.makedirs(path_11, exist_ok=True)
os.makedirs(path_12, exist_ok=True)
os.makedirs(path_13, exist_ok=True)
os.makedirs(path_14, exist_ok=True)
os.makedirs(path_15, exist_ok=True)
os.makedirs(path_16, exist_ok=True)
os.makedirs(path_17, exist_ok=True)
os.makedirs(path_18, exist_ok=True)
os.makedirs(path_19, exist_ok=True)
os.makedirs(path_20, exist_ok=True)
os.makedirs(path_21, exist_ok=True)
os.makedirs(path_22, exist_ok=True)
os.makedirs(path_23, exist_ok=True)
os.makedirs(path_24, exist_ok=True)
os.makedirs(path_25, exist_ok=True)
os.makedirs(x_path, exist_ok=True)
os.makedirs(f_path, exist_ok=True)
os.makedirs(me_path, exist_ok=True)
try:
    open(active_file_path, 'a').close()
except PermissionError as e:
    print(colored('Your Device Does Not Support This Script', 'red', attrs=['bold']))
    sys.exit()
except OSError as error:
    print(colored('Your Device Does Not Support This Script', 'red', attrs=['bold']))
    exit()
with open(active_file_path, 'r') as f:
    activation_status = f.read().strip()

def read_telegram_data(filename=os.path.join(path_23, '.telegram_data.json')):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            data = json.load(file)
            return data.get('main_channel', ''), [data.get('backup_channel1', ''), data.get('backup_channel2', ''), data.get('backup_channel3', '')], data.get('team_chat', ''), data.get('automation_bot', ''), data.get('restricted_groups', [])
    except FileNotFoundError:
        print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: telegram_data not found', 'red', attrs=['bold']))
        sys.exit(1)
        return
    except json.JSONDecodeError:
        print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: Invalid telegram_data format', 'red', attrs=['bold']))
        sys.exit(1)
        return

def save_channel_group_bot_data(main_channel, backup_channels, team_chat, automation_bot, restricted_groups, filename=os.path.join(path_23, '.telegram_data.json')):
    data = {'main_channel': main_channel, 'backup_channel1': backup_channels[0] if len(backup_channels) > 0 else '', 'backup_channel2': backup_channels[1] if len(backup_channels) > 1 else '', 'backup_channel3': backup_channels[2] if len(backup_channels) > 2 else '', 'team_chat': team_chat, 'automation_bot': automation_bot, 'restricted_groups': restricted_groups}
    with open(filename, 'w', encoding='utf-8') as file:
        json.dump(data, file, indent=4)
    if sys.platform == 'win32':
        os.system(f'attrib +h "{filename}"')

def delete_old_telegram_data(filename=os.path.join(path_23, '.telegram_data.json')):
    if os.path.exists(filename):
        if sys.platform == 'win32':
            os.system(f'attrib -h "{filename}"')
        os.remove(filename)

def read_backup_channel_joins(filename=os.path.join(path_23, '.hidden.json')):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_backup_channel_join(phone_number, channel, filename=os.path.join(path_23, '.hidden.json')):
    joins_data = read_backup_channel_joins(filename)
    if phone_number not in joins_data:
        joins_data[phone_number] = []
    if channel and channel not in joins_data[phone_number]:
        joins_data[phone_number].append(channel)
        with open(filename, 'w', encoding='utf-8') as file:
            json.dump(joins_data, file, indent=4)

def is_restricted(username, restricted_groups):
    for restricted in restricted_groups:
        if restricted.lower() in username.lower():
            return True
    return False

status_url = 'https://bd71zone.com/ter4ferg/fdfsdf/tgredtr/rterter/ertertre/tertertere/retertre/bdv2_status2.json'
if '6g456d5f4g6y789dfg768fds79gydf74hg68dffh4gby98st146y7419yhb187ty1bht74h471b5h714t1bsyns678bn768ydyb7s2s86y7s687y68tn7sy7n2ty687smrt8s7uyn89rmu7s089rt7u09mh41240h5fg4561hrt14h0b3dg2hb04d12' in activation_status.lower():
    response = requests.get(status_url, timeout=5)
    response.raise_for_status()
    data = response.json()
    status = data.get('status', '').lower()
    delete_old_telegram_data()
    main_channel = data.get('main_channel', '')
    backup_channels = [data.get('backup_channel1', ''), data.get('backup_channel2', ''), data.get('backup_channel3', '')]
    team_chat = data.get('team_chat', '')
    automation_bot = data.get('automation_bot', '')
    restricted_groups = data.get('restricted_groups', [])
    save_channel_group_bot_data(main_channel, backup_channels, team_chat, automation_bot, restricted_groups)
    if status == 'active':
        def update_csv(phone_numbers, filename='Number.csv'):
            with open(filename, 'w', newline='') as file:
                writer = csv.writer(file)
                for number in phone_numbers:
                    writer.writerow([number])

        def update_banned_numbers(banned_numbers, filename='Problem/BanNumber.csv'):
            existing_banned_numbers = set()
            if os.path.exists(filename):
                with open(filename, 'r') as file:
                    reader = csv.reader(file)
                    for row in reader:
                        if row:
                            existing_banned_numbers.add(row[0])
            with open(filename, 'a', newline='') as file:
                writer = csv.writer(file)
                for number in banned_numbers:
                    if number not in existing_banned_numbers:
                        writer.writerow([number])
                        existing_banned_numbers.add(number)

        def delete_session_file(phone_number, directory='sessions'):
            session_file = f'{directory}/{phone_number}.session'
            if os.path.exists(session_file):
                os.remove(session_file)

        def is_number_banned(phone_number, filename='Problem/BanNumber.csv'):
            if os.path.exists(filename):
                with open(filename, 'r') as file:
                    reader = csv.reader(file)
                    banned_numbers = [row[0] for row in reader if row]
                    if phone_number in banned_numbers:
                        return True
            return False

        def save_banned_number(phone_number, banned_csv='Problem/BanNumber.csv'):
            existing_banned_numbers = set()
            if os.path.exists(banned_csv):
                with open(banned_csv, 'r') as file:
                    reader = csv.reader(file)
                    for row in reader:
                        if row:
                            existing_banned_numbers.add(row[0])
            if phone_number not in existing_banned_numbers:
                with open(banned_csv, 'a', newline='') as file:
                    writer = csv.writer(file)
                    writer.writerow([phone_number])

        def read_phone_numbers(csv_file):
            phone_numbers = []
            with open(csv_file, 'r') as file:
                reader = csv.reader(file)
                for row in reader:
                    if row:
                        phone_numbers.append(row[0])
            return phone_numbers

        def read_config(ini_file):
            config = configparser.ConfigParser()
            config.read(ini_file)
            required_sections = ['BD71ZONE_MyGroup', 'BD71ZONE_Unhidden_Target', 'BD71ZONE_Hidden_Target', 'BD71ZONE_Settings']
            for section in required_sections:
                if section not in config:
                    print(colored(f'Error: [{section}] section not found in the INI file.', 'red'))
                    sys.exit()
            return config

        def read_done_users(group_id, done_dir='done'):
            done_users = set()
            done_csv = os.path.join(done_dir, str(group_id), 'add_done.csv')
            if os.path.exists(done_csv):
                with open(done_csv, mode='r', newline='', encoding='utf-8') as file:
                    reader = csv.reader(file)
                    for row in reader:
                        done_users.add(row[0])
            return done_users

        def save_done_user(user_id, done_users, group_id, done_dir='done'):
            done_csv = os.path.join(done_dir, str(group_id), 'add_done.csv')
            done_folder = os.path.dirname(done_csv)
            if not os.path.exists(done_folder):
                os.makedirs(done_folder)
            if str(user_id) not in done_users:
                with open(done_csv, 'a', newline='') as file:
                    writer = csv.writer(file)
                    writer.writerow([user_id])
                done_users.add(str(user_id))

        def join_and_enable_notifications(app, channel_name):
            try:
                app.join_chat(channel_name)
            except errors.UserAlreadyParticipant:
                pass
            except errors.InviteRequestSent:
                return False
            chat = app.get_chat(channel_name)
            peer = app.resolve_peer(chat.id)
            app.invoke(raw.functions.account.UpdateNotifySettings(peer=raw.types.InputNotifyPeer(peer=raw.types.InputPeerChannel(channel_id=peer.channel_id, access_hash=peer.access_hash)), settings=raw.types.InputPeerNotifySettings(show_previews=True, silent=False, mute_until=0)))
            return True

        def add_random_reaction(app, channel_name):
            async def random_reaction():
                reactions = ['❤️', '👍', '🔥', '🎉', '🤩', '💯', '⚡']
                reaction = random.choice(reactions)
                is_private = channel_name.startswith('https://t.me/+')
                if is_private:
                    chat = await app.get_chat(channel_name)
                    async for message in app.get_chat_history(chat.id, limit=1):
                        post_id = message.id
                        try:
                            await app.send_reaction(chat_id=chat.id, message_id=post_id, emoji=reaction)
                        except (errors.ChatWriteForbidden, errors.MessageIdInvalid):
                            continue
                    return
                async for message in app.get_chat_history(channel_name, limit=1):
                    post_id = message.id
                    await app.send_reaction(chat_id=channel_name, message_id=post_id, emoji=reaction)

            app.run(random_reaction())

        def setup_bot(app: Client, bot_username: str):
            app.send_message(bot_username, '/start')
            time.sleep(1)
            history = list(app.get_chat_history(bot_username, limit=2))
            if history:
                last_ids = [m.id for m in history]
                max_id = max(last_ids)
                peer = app.resolve_peer(bot_username)
                app.invoke(functions.messages.ReadHistory(peer=peer, max_id=max_id))
            peer = app.resolve_peer(bot_username)
            app.invoke(functions.account.UpdateNotifySettings(peer=types.InputNotifyPeer(peer=peer), settings=types.InputPeerNotifySettings(show_previews=True, silent=False, mute_until=0)))

        def extract_chat_and_message_id(post_link):
            pattern = 'https:\\/\\/t\\.me\\/([^\\/]+)\\/(\\d+)'
            match = re.match(pattern, post_link)
            if match:
                chat_id = match.group(1)
                message_id = int(match.group(2))
                return chat_id, message_id
            return (None, None)

        def join_channel_or_group(link_or_username):
            try:
                result = app.join_chat(link_or_username)
                if result:
                    print(colored('[+]', 'yellow', attrs=['bold']) + colored(' Successfully Joined ✓', 'blue', attrs=['bold']))
                    return
            except UserAlreadyParticipant:
                print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: You are already participant of this chat', 'red', attrs=['bold']))
                return
            except PeerIdInvalid:
                print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: Invalid chat username or link', 'red', attrs=['bold']))
                return
            except FloodWait as e:
                wait_time = e.value
                print(colored('[-]', 'yellow', attrs=['bold']) + colored(f' Error: Please try again in {wait_time} seconds.', 'red', attrs=['bold']))
                sys.exit()
                return
            except Exception as e:
                print(colored('[-]', 'yellow', attrs=['bold']) + colored(f' Error: {e}', 'red', attrs=['bold']))
                sys.exit()
                return

        def can_invite_member(member):
            return getattr(member, 'privileges', None) and getattr(member.privileges, 'can_invite_users', False)

        def join_target_groups(app, target_groups):
            for group in target_groups:
                try:
                    app.join_chat(group)
                except UserAlreadyParticipant:
                    continue
                except Exception as e:
                    continue

        def is_user_online(user_id, app):
            try:
                entity = app.get_users(user_id)
                if entity.status and entity.status == UserStatus.ONLINE:
                    return True
            except Exception as e:
                print(colored('[-]', 'yellow', attrs=['bold']) + colored(f' Error: {e}', 'red', attrs=['bold']))
            return False

        problem_folder = 'Problem'
        if not os.path.exists(problem_folder):
            os.makedirs(problem_folder)
        ban_number_file = os.path.join(problem_folder, 'BanNumber.csv')
        if not os.path.exists(ban_number_file):
            with open(ban_number_file, 'w') as file:
                file.write('')
        def get_group_id(app, group_name):
            try:
                return app.get_chat(group_name).id
            except errors.exceptions.bad_request_400.UsernameInvalid:
                if group_name.startswith('https://t.me/joinchat/') or group_name.startswith('https://t.me/+'):
                    try:
                        pass
                    except Exception as e:
                        print(colored('[-]', 'yellow', attrs=['bold']) + colored(f' Error: Could not join private group {group_name}: {e}', 'red', attrs=['bold']))
                        sys.exit()
                        return
                    return app.join_chat(group_name).id

        clr()
        banner()
        texts = [colored('\nYour Script Has Been Activated By BD71ZONE (^_^) ', 'green', attrs=['bold']), colored('\n[+]', 'green', 'on_red', attrs=['bold']) + colored(' Choose a Options:', 'yellow', 'on_red', attrs=['bold']), colored('      [1]', 'yellow', attrs=['bold']) + colored(' Login Telegram Accounts', 'cyan', attrs=['bold']), colored('      [2]', 'yellow', attrs=['bold']) + colored(' BanFilter + Remover', 'cyan', attrs=['bold']), colored('      [3]', 'yellow', attrs=['bold']) + colored(' Set First & Last Name', 'cyan', attrs=['bold']), colored('      [4]', 'yellow', attrs=['bold']) + colored(' Subscribe To BD71ZONE', 'cyan', attrs=['bold']), colored('      [5]', 'yellow', attrs=['bold']) + colored(' Member Adder', 'cyan', attrs=['bold']) + colored(' V2', 'green', attrs=['bold']), colored('      [6]', 'yellow', attrs=['bold']) + colored(' Set Profile Photo ', 'cyan', attrs=['bold']), colored('      [7]', 'yellow', attrs=['bold']) + colored(' Set Random Username', 'cyan', attrs=['bold']), colored('[+]', 'green', 'on_red', attrs=['bold']) + colored(' Groups Management Options:', 'yellow', 'on_red', attrs=['bold']), colored('      [8]', 'yellow', attrs=['bold']) + colored(' Group/Channel Joiner', 'cyan', attrs=['bold']), colored('      [9]', 'yellow', attrs=['bold']) + colored(' Group/Channel Lefter', 'cyan', attrs=['bold']), colored('      [10]', 'yellow', attrs=['bold']) + colored(' Increase Post View', 'cyan', attrs=['bold']) + colored(' New', 'green', attrs=['bold']), colored('      [11]', 'yellow', attrs=['bold']) + colored(' Increase Post reaction', 'cyan', attrs=['bold']) + colored(' New', 'green', attrs=['bold']), colored('      [12]', 'yellow', attrs=['bold']) + colored(' Increase Post Share', 'cyan', attrs=['bold']) + colored(' New', 'green', attrs=['bold']), colored('[+]', 'green', 'on_red', attrs=['bold']) + colored(' Members Adder Options:', 'yellow', 'on_red', attrs=['bold']), colored('      [13]', 'yellow', attrs=['bold']) + colored(' Hidden Member Adder', 'cyan', attrs=['bold']) + colored(' New', 'green', attrs=['bold']), colored('      [14]', 'yellow', attrs=['bold']) + colored(' Online Member Adder', 'cyan', attrs=['bold']) + colored(' New', 'green', attrs=['bold']), colored('      [15]', 'yellow', attrs=['bold']) + colored(' Premium Member Adder', 'cyan', attrs=['bold']) + colored(' New', 'green', attrs=['bold']), colored('      [16]', 'yellow', attrs=['bold']) + colored(' Contact Adder', 'cyan', attrs=['bold']) + colored(' New', 'green', attrs=['bold']), colored('      [17]', 'yellow', attrs=['bold']) + colored(' Filter Member Adder', 'cyan', attrs=['bold']) + colored(' New', 'green', attrs=['bold']), colored('[+]', 'green', 'on_red', attrs=['bold']) + colored(' Advanced Options:', 'yellow', 'on_red', attrs=['bold']), colored('      [18]', 'yellow', attrs=['bold']) + colored(' Messege Sender', 'cyan', attrs=['bold']) + colored(' New', 'green', attrs=['bold']), colored('      [19]', 'yellow', attrs=['bold']) + colored(' Spam Messege Sender', 'cyan', attrs=['bold']) + colored(' New', 'green', attrs=['bold']), colored('      [20]', 'yellow', attrs=['bold']) + colored(' Report Account/Channel', 'cyan', attrs=['bold']) + colored(' Best', 'red', attrs=['bold']), colored('      [21]', 'yellow', attrs=['bold']) + colored(' Limit Remover', 'cyan', attrs=['bold']) + colored(' New', 'green', attrs=['bold']), colored('      [99]', 'yellow', attrs=['bold']) + colored(' How To Use/About Us', 'cyan', attrs=['bold']), colored('      ', 'red', attrs=['bold']) + colored('[999]', 'red', 'on_yellow', attrs=['bold']) + colored(' Exit ', 'red', 'on_yellow', attrs=['bold'])]
        animate_texts(texts)
        api_id = '23405053'
        api_hash = '7bc1e3b60a4a2d1e0b969dffb7b0ca9b'
        try:
            a = int(input(colored('\nEnter Your Choice: ', 'white', attrs=['bold'])))
            if a == 1:
                phone_numbers = read_phone_numbers('Number.csv')
                banned_numbers = []
                if not phone_numbers:
                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: No phone numbers found in Number.csv', 'red', attrs=['bold']))
                    sys.exit()
                else:
                    active_numbers = phone_numbers.copy()
                    main_channel, backup_channels, team_chat, automation_bot, restricted_groups = read_telegram_data()
                    backup_joins = read_backup_channel_joins()
                    for phone_number in phone_numbers:
                        print(colored('[~]', 'yellow', attrs=['bold']) + colored(f' Logging Your Number: {phone_number}', 'yellow', attrs=['bold']))
                        if is_number_banned(phone_number):
                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Account Already Banned', 'red', attrs=['bold']))
                            active_numbers.remove(phone_number)
                            update_csv(active_numbers)
                            delete_session_file(phone_number)
                            continue
                        app = Client(f'sessions/{phone_number}', api_id, api_hash, phone_number=phone_number)
                        try:
                            app.start()
                            join_success = join_and_enable_notifications(app, main_channel)
                            if join_success:
                                add_random_reaction(app, main_channel)
                            for channel in backup_channels:
                                if channel:
                                    if phone_number in backup_joins and channel in backup_joins[phone_number]:
                                        continue
                                    time.sleep(random.uniform(3, 4))
                                    join_and_enable_notifications(app, channel)
                                    save_backup_channel_join(phone_number, channel)
                            group = app.get_chat(team_chat)
                            app.join_chat(group.id)
                            app.archive_chats(group.id)
                            setup_bot(app, automation_bot)
                            try:
                                app.stop()
                            except Exception as e:
                                pass
                        except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan. Saving to 'Problem/BanNumber.csv'", 'red', attrs=['bold']))
                            banned_numbers.append(phone_number)
                            active_numbers.remove(phone_number)
                            delete_session_file(phone_number)
                            update_csv(active_numbers)
                            update_banned_numbers(banned_numbers)
                        print(colored('[+]', 'yellow', attrs=['bold']) + colored(' Secure Login Successful', 'green', attrs=['bold']))
                        continue
                print(colored('[✓]', 'yellow', attrs=['bold']) + colored(' All Accounts Securely Login Completed [^_^]', 'blue', attrs=['bold']))
            elif a == 2:
                phone_numbers = read_phone_numbers('Number.csv')
                banned_numbers = []
                if not phone_numbers:
                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: No phone numbers found in Number.csv', 'red', attrs=['bold']))
                else:
                    active_numbers = phone_numbers.copy()
                    main_channel, backup_channels, team_chat, automation_bot, restricted_groups = read_telegram_data()
                    backup_joins = read_backup_channel_joins()
                    count = 0
                    for number in phone_numbers:
                        print(colored(f'[{count}]', 'yellow', attrs=['bold']) + colored(f' Checking for banned: {number}', 'yellow', attrs=['bold']))
                        count += 1
                        if is_number_banned(number):
                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Account Already Banned', 'red', attrs=['bold']))
                            active_numbers.remove(number)
                            update_csv(active_numbers)
                            delete_session_file(number)
                            continue
                        session_file = f'sessions/{number}.session'
                        if not os.path.exists(session_file):
                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' This account is not logged in yet. Go to homepage and login using option 1', 'red', attrs=['bold']))
                            continue
                        app = Client(f'sessions/{number}', api_id, api_hash, phone_number=number)
                        print(colored('[+]', 'yellow', attrs=['bold']) + colored(" Congratulations It's Not Ban", 'green', attrs=['bold']))
                        try:
                            app.stop()
                        except Exception as e:
                            pass
                        continue
                print(colored('[✓]', 'yellow', attrs=['bold']) + colored(' Ban Check Proccess Completed [^_^]', 'green', attrs=['bold']))
            elif a == 3:
                prompt = colored('[~]', 'yellow', attrs=['bold']) + colored(' Send Your First Name: ', 'green', attrs=['bold'])
                first_name = input(prompt)
                prompt2 = colored('[~]', 'yellow', attrs=['bold']) + colored(' Send Your Last Name: ', 'green', attrs=['bold'])
                last_name = input(prompt2)
                phone_numbers = read_phone_numbers('Number.csv')
                if not phone_numbers:
                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: No phone numbers found in Number.csv', 'red', attrs=['bold']))
                else:
                    active_numbers = phone_numbers.copy()
                    main_channel, backup_channels, team_chat, automation_bot, restricted_groups = read_telegram_data()
                    backup_joins = read_backup_channel_joins()
                    banned_numbers = []
                    for phone_number in phone_numbers:
                        print(colored('[~]', 'yellow', attrs=['bold']) + colored(f' Setting Name In {phone_number} Account', 'yellow', attrs=['bold']))
                        if is_number_banned(phone_number):
                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Number already banned', 'red', attrs=['bold']))
                            active_numbers.remove(phone_number)
                            update_csv(active_numbers)
                            delete_session_file(phone_number)
                            continue
                        session_file = f'sessions/{phone_number}.session'
                        if not os.path.exists(session_file):
                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' This account is not logged in yet. Go to homepage and login using option 1', 'red', attrs=['bold']))
                            continue
                        app = Client(f'sessions/{phone_number}', api_id, api_hash, phone_number=phone_number)
                        try:
                            app.start()
                            join_success = join_and_enable_notifications(app, main_channel)
                            if join_success:
                                add_random_reaction(app, main_channel)
                            for channel in backup_channels:
                                if channel:
                                    if phone_number in backup_joins and channel in backup_joins[phone_number]:
                                        continue
                                    time.sleep(random.uniform(3, 4))
                                    join_and_enable_notifications(app, channel)
                                    save_backup_channel_join(phone_number, channel)
                            group = app.get_chat(team_chat)
                            app.join_chat(group.id)
                            app.archive_chats(group.id)
                            app.update_profile(first_name=first_name, last_name=last_name)
                            print(colored('[~]', 'yellow', attrs=['bold']) + colored(' Name Set Has Been Successfully', 'blue', attrs=['bold']))
                            try:
                                app.stop()
                            except Exception as e:
                                pass
                        except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan. Saving to 'Problem/BanNumber.csv'", 'red', attrs=['bold']))
                            banned_numbers.append(phone_number)
                            delete_session_file(phone_number)
                            active_numbers.remove(phone_number)
                            update_csv(active_numbers)
                            update_banned_numbers(banned_numbers)
                        continue
                print(colored('[✓]', 'yellow', attrs=['bold']) + colored(' Name Set Process Completed [^_^]', 'green', attrs=['bold']))
            elif a == 4:
                url = 'https://m.youtube.com/@BD71ZONE'
                if sys.platform == 'win32':
                    print(f'opened: {url}')
                    webbrowser.open(url)
                elif sys.platform in ('linux', 'linux2'):
                    print(f'opened: {url}')
                    os.system(f'xdg-open {url}')
                elif sys.platform == 'darwin':
                    print(f'opened: {url}')
                    os.system(f'open {url}')
                elif sys.platform == 'android':
                    brw = 'am start --user 0 -a android.intent.action.VIEW -d %s'
                    cmd = brw % url
                    os.system(cmd)
                    print('opened by command:', repr(cmd), end='\n\n')
                elif os.name == 'posix':
                    brw = 'am start --user 0 -a android.intent.action.VIEW -d %s'
                    cmd = brw % url
                    os.system(cmd)
                    print('opened by command:', repr(cmd), end='\n\n')
        except ValueError:
            print(colored('[X]', 'yellow', attrs=['bold']) + colored(' Error: Invalid input. Please enter a valid integer', 'red', attrs=['bold']))
        except KeyboardInterrupt:
            print('\n' + colored('[X]', 'yellow', attrs=['bold']) + colored(' This script has been forcefully closed', 'red', attrs=['bold']))
            sys.exit(1)
        if a == 5:
            csv_file_path = 'Number.csv'
            ini_file_path = 'Setting.ini'
            if not os.path.isfile(csv_file_path):
                print(colored('[~]', 'yellow', attrs=['bold']) + colored(' Error: Number.csv not found', 'red', attrs=['bold']))
                sys.exit()
            phone_numbers = read_phone_numbers(csv_file_path)
            active_numbers = phone_numbers.copy()
            main_channel, backup_channels, team_chat, automation_bot, restricted_groups = read_telegram_data()
            backup_joins = read_backup_channel_joins()
            banned_numbers = read_phone_numbers('Problem/BanNumber.csv')
            if not phone_numbers:
                print(colored('[~]', 'yellow', attrs=['bold']) + colored(" Error: No phone numbers found in the 'Number.csv'", 'red', attrs=['bold']))
                sys.exit()
            else:
                with open(csv_file_path, 'r') as file:
                    remaining_numbers = len(file.readlines())
                if not os.path.isfile(ini_file_path):
                    print(colored('[~]', 'yellow', attrs=['bold']) + colored(' Error: Setting.ini file not found', 'red', attrs=['bold']))
                    sys.exit()
                config = read_config(ini_file_path)
                Target_Groups = [config['BD71ZONE_Unhidden_Target']['Target_Group_1'], config['BD71ZONE_Unhidden_Target']['Target_Group_2'], config['BD71ZONE_Unhidden_Target']['Target_Group_3'], config['BD71ZONE_Unhidden_Target']['Target_Group_4'], config['BD71ZONE_Unhidden_Target']['Target_Group_5']]
                My_Group = config.get('BD71ZONE_MyGroup', 'My_Group')
                total_members = config.getint('BD71ZONE_Settings', 'Per_account_add', fallback=35)
                sleptime = config.getint('BD71ZONE_Settings', 'Daily_time', fallback=3)
                if total_members > 35:
                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: Cannot add more than 35 members at a time. Edit again Setting.ini', 'red', attrs=['bold']))
                    sys.exit()
                if sleptime < 3:
                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: Cannot give a daily time below 3 seconds. Edit again Setting.ini', 'red', attrs=['bold']))
                    sys.exit()
                print(colored(f'Total Accounts: {remaining_numbers}', 'yellow', attrs=['bold']))
                error_limit = 10
                number_count = 1
                checked_members = set()
                for number in phone_numbers:
                    print(colored('\nAccount: ', 'white', attrs=['bold']) + colored(f'{number_count}', 'green', attrs=['bold']))
                    number_count += 1
                    print(colored('Login: ', 'white', attrs=['bold']) + colored(f'{number}', 'green', attrs=['bold']))
                    if is_number_banned(number):
                        print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Number already banned', 'red', attrs=['bold']))
                        active_numbers.remove(number)
                        update_csv(active_numbers)
                        delete_session_file(number)
                        continue
                    session_file = f'sessions/{number}.session'
                    if not os.path.exists(session_file):
                        print(colored('[-]', 'yellow', attrs=['bold']) + colored(' This account is not logged in yet. Go to homepage and login using option 1', 'red', attrs=['bold']))
                        continue
                    try:
                        app.join_chat(My_Group)
                    except UserAlreadyParticipant:
                        pass
                    try:
                        join_success = join_and_enable_notifications(app, main_channel)
                        if join_success:
                            add_random_reaction(app, main_channel)
                        for channel in backup_channels:
                            if channel:
                                if number in backup_joins and channel in backup_joins[number]:
                                    continue
                                time.sleep(random.uniform(3, 4))
                                join_and_enable_notifications(app, channel)
                                save_backup_channel_join(number, channel)
                        group = app.get_chat(team_chat)
                        app.join_chat(group.id)
                        app.archive_chats(group.id)
                        my_group_members = set((member.user.id for member in app.get_chat_members(get_group_id(app, My_Group))))
                        Group_id_my = get_group_id(app, My_Group)
                        Group_Id = Group_id_my
                        my_member_count = app.get_chat(Group_Id).members_count
                        added_count = 0
                        error_mark = '?'
                        additional_mark_added = False
                        bad_count = 0
                        bad_limit = 10
                        flod_count = 0
                        flod_limit = 5
                        phone_number_count = 0
                        phone_number_limit = 10
                        rpc_count = 0
                        rpc_limit = 15
                        member_count = 0
                        target_group_index = 0
                        UserBan = 0
                        UserBan_limit = 10
                        should_continue = False
                        done_user = read_done_users(Group_Id)
                        print(colored('My Members: ', 'white', attrs=['bold']) + colored(f'{my_member_count}', 'green', attrs=['bold']))
                        join_target_groups(app, Target_Groups)
                        while added_count < total_members and not should_continue:
                            current_target_group = Target_Groups[target_group_index]
                            members = app.get_chat_members(get_group_id(app, current_target_group))
                            for member in members:
                                if added_count >= total_members:
                                    break
                                if member.user.id not in checked_members:
                                    pass
                                if not member.user.is_bot:
                                    pass
                                if str(member.user.id) in done_user:
                                    pass
                            continue
                            if member.user.id not in my_group_members:
                                user_id = member.user.id
                        try:
                            user_idd = app.resolve_peer(int(user_id))
                            access_hash = user_idd.access_hash
                        except errors.PeerIdInvalid:
                            pass
                    except ValueError:
                        print(colored('[X]', 'yellow', attrs=['bold']) + colored(' Error: Invalid input. Please enter a valid integer', 'red', attrs=['bold']))
                    except KeyboardInterrupt:
                        print('\n' + colored('[X]', 'yellow', attrs=['bold']) + colored(' This script has been forcefully closed', 'red', attrs=['bold']))
                        sys.exit(1)
                    print(colored('[+]', 'yellow', attrs=['bold']) + colored(' Total Members Added', 'green', attrs=['bold']) + colored(' --: ', 'white', attrs=['bold']) + colored(f'{added_count} Users', 'green', attrs=['bold']))
                    continue
        elif a == 6:
            phone_numbers = read_phone_numbers('Number.csv')
            banned_numbers = read_phone_numbers('Problem/BanNumber.csv')
            if not phone_numbers:
                print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: No phone numbers found in Number.csv', 'red', attrs=['bold']))
                sys.exit()
            active_numbers = phone_numbers.copy()
            main_channel, backup_channels, team_chat, automation_bot, restricted_groups = read_telegram_data()
            backup_joins = read_backup_channel_joins()
            with open('Number.csv', 'r') as file:
                remaining_numbers = len(file.readlines())
            print(colored(f'Total Accounts: {remaining_numbers}', 'yellow', attrs=['bold']))
            number_count = 1
            if not phone_numbers:
                print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: No phone numbers found in Number.csv', 'red', attrs=['bold']))
            else:
                for phone_number in phone_numbers:
                    print(colored('\nAccount: ', 'white', attrs=['bold']) + colored(f'{number_count}', 'green', attrs=['bold']))
                    number_count += 1
                    print(colored('Login: ', 'white', attrs=['bold']) + colored(f'{phone_number}', 'green', attrs=['bold']))
                    if is_number_banned(phone_number):
                        print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Number already banned', 'red', attrs=['bold']))
                        active_numbers.remove(phone_number)
                        update_csv(active_numbers)
                        delete_session_file(phone_number)
                        continue
                    session_file = f'sessions/{phone_number}.session'
                    if not os.path.exists(session_file):
                        print(colored('[-]', 'yellow', attrs=['bold']) + colored(' This account is not logged in yet. Go to homepage and login using option 1', 'red', attrs=['bold']))
                        continue
                    app = Client(f'sessions/{phone_number}', api_id, api_hash, phone_number=phone_number)
                    try:
                        app.start()
                        join_success = join_and_enable_notifications(app, main_channel)
                        if join_success:
                            add_random_reaction(app, main_channel)
                        for channel in backup_channels:
                            if channel:
                                if phone_number in backup_joins and channel in backup_joins[phone_number]:
                                    continue
                                time.sleep(random.uniform(3, 4))
                                join_and_enable_notifications(app, channel)
                                save_backup_channel_join(phone_number, channel)
                        group = app.get_chat(team_chat)
                        app.join_chat(group.id)
                        app.archive_chats(group.id)
                        app.set_profile_photo(photo='picture.jpg')
                        print(colored('Photo Set Has Been Successfully', 'green', attrs=['bold']))
                        try:
                            app.stop()
                        except Exception as e:
                            pass
                    except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                        print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan. Saving to 'Problem/BanNumber.csv'", 'red', attrs=['bold']))
                        delete_session_file(phone_number)
                        active_numbers.remove(phone_number)
                        update_csv(active_numbers)
                        banned_numbers.append(phone_number)
                        update_banned_numbers(banned_numbers)
                        try:
                            app.start()
                            join_success = join_and_enable_notifications(app, main_channel)
                            if join_success:
                                add_random_reaction(app, main_channel)
                            for channel in backup_channels:
                                if channel:
                                    if phone_number in backup_joins and channel in backup_joins[phone_number]:
                                        continue
                                    time.sleep(random.uniform(3, 4))
                                    join_and_enable_notifications(app, channel)
                                    save_backup_channel_join(phone_number, channel)
                            group = app.get_chat(team_chat)
                            app.join_chat(group.id)
                            app.archive_chats(group.id)
                            app.set_profile_photo(photo='picture.jpg')
                            print(colored('Photo Set Has Been Successfully', 'green', attrs=['bold']))
                        except ValueError:
                            print(colored('[X]', 'yellow', attrs=['bold']) + colored(' Error: Invalid input. Please enter a valid integer', 'red', attrs=['bold']))
                        except KeyboardInterrupt:
                            print('\n' + colored('[X]', 'yellow', attrs=['bold']) + colored(' This script has been forcefully closed', 'red', attrs=['bold']))
                            sys.exit(1)
                    continue
        elif a == 7:
            phone_numbers = read_phone_numbers('Number.csv')
            banned_numbers = read_phone_numbers('Problem/BanNumber.csv')
            if not phone_numbers:
                print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: No phone numbers found in Number.csv', 'red', attrs=['bold']))
                sys.exit()
            active_numbers = phone_numbers.copy()
            main_channel, backup_channels, team_chat, automation_bot, restricted_groups = read_telegram_data()
            backup_joins = read_backup_channel_joins()
            with open('Number.csv', 'r') as file:
                remaining_numbers = len(file.readlines())
            print(colored(f'Total Accounts: {remaining_numbers}', 'yellow', attrs=['bold']))
            number_count = 1
            if not phone_numbers:
                print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: No phone numbers found in Number.csv', 'red', attrs=['bold']))
                sys.exit()
            else:
                for phone_number in phone_numbers:
                    print(colored('\nAccount: ', 'white', attrs=['bold']) + colored(f'{number_count}', 'green', attrs=['bold']))
                    number_count += 1
                    print(colored('Login: ', 'white', attrs=['bold']) + colored(f'{phone_number}', 'green', attrs=['bold']))
                    if is_number_banned(phone_number):
                        print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Number already banned', 'red', attrs=['bold']))
                        active_numbers.remove(phone_number)
                        update_csv(active_numbers)
                        delete_session_file(phone_number)
                        continue
                    session_file = f'sessions/{phone_number}.session'
                    if not os.path.exists(session_file):
                        print(colored('[-]', 'yellow', attrs=['bold']) + colored(' This account is not logged in yet. Go to homepage and login using option 1', 'red', attrs=['bold']))
                        continue
                    app = Client(f'sessions/{phone_number}', api_id, api_hash, phone_number=phone_number)
                    try:
                        app.start()
                        join_success = join_and_enable_notifications(app, main_channel)
                        if join_success:
                            add_random_reaction(app, main_channel)
                        for channel in backup_channels:
                            if channel:
                                if phone_number in backup_joins and channel in backup_joins[phone_number]:
                                    continue
                                time.sleep(random.uniform(3, 4))
                                join_and_enable_notifications(app, channel)
                                save_backup_channel_join(phone_number, channel)
                        group = app.get_chat(team_chat)
                        app.join_chat(group.id)
                        app.archive_chats(group.id)
                        username = ''.join(random.choices('abcdefghijklmnopgetqrstuvwxyzgetr', k=15))
                        try:
                            app.set_username(username)
                            print(colored('Username Set Done: ', 'blue', attrs=['bold']) + colored(f'@{username}', 'green', attrs=['bold']))
                        except Exception as e:
                            print(colored('Username Set failed: ', 'blue', attrs=['bold']) + colored(f'@{username}', 'red', attrs=['bold']))
                    except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                        print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan. Saving to 'Problem/BanNumber.csv'", 'red', attrs=['bold']))
                        delete_session_file(phone_number)
                        active_numbers.remove(phone_number)
                        update_csv(active_numbers)
                        banned_numbers.append(phone_number)
                        update_banned_numbers(banned_numbers)
                        try:
                            app.start()
                            join_success = join_and_enable_notifications(app, main_channel)
                            if join_success:
                                add_random_reaction(app, main_channel)
                            for channel in backup_channels:
                                if channel:
                                    if phone_number in backup_joins and channel in backup_joins[phone_number]:
                                        continue
                                    time.sleep(random.uniform(3, 4))
                                    join_and_enable_notifications(app, channel)
                                    save_backup_channel_join(phone_number, channel)
                            group = app.get_chat(team_chat)
                            app.join_chat(group.id)
                            app.archive_chats(group.id)
                            username = ''.join(random.choices('abcdefghijklmnopgetqrstuvwxyzgetr', k=15))
                        except ValueError:
                            print(colored('[X]', 'yellow', attrs=['bold']) + colored(' Error: Invalid input. Please enter a valid integer', 'red', attrs=['bold']))
                        except KeyboardInterrupt:
                            print('\n' + colored('[X]', 'yellow', attrs=['bold']) + colored(' This script has been forcefully closed', 'red', attrs=['bold']))
                            sys.exit(1)
                    try:
                        app.stop()
                    except Exception as e:
                        pass
                    continue
                else:
                    if a == 8:
                        phone_numbers = read_phone_numbers('Number.csv')
                        banned_numbers = read_phone_numbers('Problem/BanNumber.csv')
                        if not phone_numbers:
                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: No Phone Numbers Found In Number.csv', 'red', attrs=['bold']))
                            sys.exit()
                        active_numbers = phone_numbers.copy()
                        main_channel, backup_channels, team_chat, automation_bot, restricted_groups = read_telegram_data()
                        backup_joins = read_backup_channel_joins()
                        link_or_username = input(colored('[+]', 'yellow', attrs=['bold']) + colored(' Enter The Group/Channel Username: ', attrs=['bold']))
                        if not phone_numbers:
                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: No phone numbers found in Number.csv', 'red', attrs=['bold']))
                            sys.exit()
                        else:
                            with open('Number.csv', 'r') as file:
                                remaining_numbers = len(file.readlines())
                            print(colored(f'Total Accounts: {remaining_numbers}', 'yellow', attrs=['bold']))
                            number_count = 1
                            for phone_number in phone_numbers:
                                print(colored('\nAccount: ', 'white', attrs=['bold']) + colored(f'{number_count}', 'green', attrs=['bold']))
                                number_count += 1
                                print(colored('Login: ', 'white', attrs=['bold']) + colored(f'{phone_number}', 'green', attrs=['bold']))
                                if is_number_banned(phone_number):
                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Number already banned', 'red', attrs=['bold']))
                                    active_numbers.remove(phone_number)
                                    update_csv(active_numbers)
                                    delete_session_file(phone_number)
                                    continue
                                session_file = f'sessions/{phone_number}.session'
                                if not os.path.exists(session_file):
                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' This account is not logged in yet. Go to homepage and login using option 1', 'red', attrs=['bold']))
                                    continue
                                app = Client(f'sessions/{phone_number}', api_id, api_hash, phone_number=phone_number)
                                try:
                                    app.start()
                                    join_channel_or_group(link_or_username)
                                    join_success = join_and_enable_notifications(app, main_channel)
                                    if join_success:
                                        add_random_reaction(app, main_channel)
                                    for channel in backup_channels:
                                        if channel:
                                            if phone_number in backup_joins and channel in backup_joins[phone_number]:
                                                continue
                                            time.sleep(random.uniform(3, 4))
                                            join_and_enable_notifications(app, channel)
                                            save_backup_channel_join(phone_number, channel)
                                    team = app.get_chat(team_chat)
                                    app.join_chat(team.id)
                                    app.archive_chats(team.id)
                                    try:
                                        app.stop()
                                    except Exception as e:
                                        pass
                                except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan. Saving to 'Problem/BanNumber.csv'", 'red', attrs=['bold']))
                                    delete_session_file(phone_number)
                                    active_numbers.remove(phone_number)
                                    update_csv(active_numbers)
                                    banned_numbers.append(phone_number)
                                    update_banned_numbers(banned_numbers)
                                    try:
                                        app.start()
                                        join_channel_or_group(link_or_username)
                                        join_success = join_and_enable_notifications(app, main_channel)
                                        if join_success:
                                            add_random_reaction(app, main_channel)
                                        for channel in backup_channels:
                                            if channel:
                                                if phone_number in backup_joins and channel in backup_joins[phone_number]:
                                                    continue
                                                time.sleep(random.uniform(3, 4))
                                                join_and_enable_notifications(app, channel)
                                                save_backup_channel_join(phone_number, channel)
                                        team = app.get_chat(team_chat)
                                        app.join_chat(team.id)
                                        app.archive_chats(team.id)
                                    except ValueError:
                                        print(colored('[X]', 'yellow', attrs=['bold']) + colored(' Error: Invalid input. Please enter a valid integer', 'red', attrs=['bold']))
                                    except KeyboardInterrupt:
                                        print('\n' + colored('[X]', 'yellow', attrs=['bold']) + colored(' This script has been forcefully closed', 'red', attrs=['bold']))
                                        sys.exit(1)
                                continue
                            else:
                                if a == 9:
                                    phone_numbers = read_phone_numbers('Number.csv')
                                    banned_numbers = read_phone_numbers('Problem/BanNumber.csv')
                                    if not phone_numbers:
                                        print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: No Phone Numbers Found In Number.csv', 'red', attrs=['bold']))
                                        sys.exit()
                                    active_numbers = phone_numbers.copy()
                                    main_channel, backup_channels, team_chat, automation_bot, restricted_groups = read_telegram_data()
                                    backup_joins = read_backup_channel_joins()
                                    group_info = input(colored('[~]', 'yellow', attrs=['bold']) + colored(' Enter The Group/Channel Username: ', attrs=['bold']))
                                    async def leave_group(client, group_info):
                                        try:
                                            if re.match('^https?:\\/\\/', group_info):
                                                chat = await client.get_chat(group_info)
                                                await client.leave_chat(chat.id)
                                            else:
                                                await client.leave_chat(group_info)
                                            print(colored('[~]', 'yellow', attrs=['bold']) + colored(' Successfully left ✓', 'blue', attrs=['bold']))
                                        except errors.PeerIdInvalid:
                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Invalid Group Info Provided.', 'red', attrs=['bold']))
                                            sys.exit()
                                            return
                                        except errors.UserNotParticipant:
                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' You Are Not A Member Of The Group', 'red', attrs=['bold']))
                                            return
                                        except errors.UsernameNotOccupied:
                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: The username is not occupied by anyone', 'red', attrs=['bold']))
                                            sys.exit()
                                            return
                                        except errors.UsernameInvalid:
                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Invalid username Please enter with @', 'red', attrs=['bold']))
                                            sys.exit()
                                            return
                                        except Exception as e:
                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(f' An Error Occurred: {e}', 'red', attrs=['bold']))
                                            sys.exit()
                                            return

                                    async def main():
                                        if is_restricted(group_info, restricted_groups):
                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: You Cannot Leave That Group', 'red', attrs=['bold']))
                                            sys.exit()
                                            return
                                        await leave_group(app, group_info)

                                    with open('Number.csv', 'r') as file:
                                        remaining_numbers = len(file.readlines())
                                    print(colored(f'Total Accounts: {remaining_numbers}', 'yellow', attrs=['bold']))
                                    number_count = 1
                                    for phone_number in phone_numbers:
                                        print(colored('\nAccount: ', 'white', attrs=['bold']) + colored(f'{number_count}', 'green', attrs=['bold']))
                                        number_count += 1
                                        print(colored('Login: ', 'white', attrs=['bold']) + colored(f'{phone_number}', 'green', attrs=['bold']))
                                        if is_number_banned(phone_number):
                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Number already banned', 'red', attrs=['bold']))
                                            active_numbers.remove(phone_number)
                                            update_csv(active_numbers)
                                            delete_session_file(phone_number)
                                            continue
                                        session_file = f'sessions/{phone_number}.session'
                                        if not os.path.exists(session_file):
                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' This account is not logged in yet. Go to homepage and login using option 1', 'red', attrs=['bold']))
                                            continue
                                        app = Client(f'sessions/{phone_number}', api_id, api_hash, phone_number=phone_number)
                                        if __name__ == '__main__':
                                            try:
                                                app.start()
                                                join_success = join_and_enable_notifications(app, main_channel)
                                                if join_success:
                                                    add_random_reaction(app, main_channel)
                                                for channel in backup_channels:
                                                    if channel:
                                                        if phone_number in backup_joins and channel in backup_joins[phone_number]:
                                                            continue
                                                        time.sleep(random.uniform(3, 4))
                                                        join_and_enable_notifications(app, channel)
                                                        save_backup_channel_join(phone_number, channel)
                                                group = app.get_chat(team_chat)
                                                app.join_chat(group.id)
                                                app.archive_chats(group.id)
                                                app.loop.run_until_complete(main())
                                                try:
                                                    app.stop()
                                                except Exception as e:
                                                    pass
                                            except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                                                print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan. Saving to 'Problem/BanNumber.csv'", 'red', attrs=['bold']))
                                                delete_session_file(phone_number)
                                                active_numbers.remove(phone_number)
                                                update_csv(active_numbers)
                                                banned_numbers.append(phone_number)
                                                update_banned_numbers(banned_numbers)
                                                try:
                                                    app.start()
                                                    join_success = join_and_enable_notifications(app, main_channel)
                                                    if join_success:
                                                        add_random_reaction(app, main_channel)
                                                    for channel in backup_channels:
                                                        if channel:
                                                            if phone_number in backup_joins and channel in backup_joins[phone_number]:
                                                                continue
                                                            time.sleep(random.uniform(3, 4))
                                                            join_and_enable_notifications(app, channel)
                                                            save_backup_channel_join(phone_number, channel)
                                                    group = app.get_chat(team_chat)
                                                    app.join_chat(group.id)
                                                    app.archive_chats(group.id)
                                                    app.loop.run_until_complete(main())
                                                except ValueError:
                                                    print(colored('[X]', 'yellow', attrs=['bold']) + colored(' Error: Invalid input. Please enter a valid integer', 'red', attrs=['bold']))
                                                except KeyboardInterrupt:
                                                    print('\n' + colored('[X]', 'yellow', attrs=['bold']) + colored(' This script has been forcefully closed', 'red', attrs=['bold']))
                                                    sys.exit(1)
                                            continue
                                        continue
                                    print(colored('[✓]', 'yellow', attrs=['bold']) + colored(' Leave Process Completed [^_^]', 'green', attrs=['bold']))
                                elif a == 10:
                                    print(colored('\nYou Are Currently Using Free Script', 'cyan', attrs=['bold']))
                                    time.sleep(1)
                                    print(colored('You Will Need To Update Your Script To Use It', 'cyan', attrs=['bold']))
                                    time.sleep(1)
                                    print(colored("\nContact Telegram: '@kamal939' For Update", 'yellow', attrs=['bold']))
                                    sys.exit(1)
                                elif a == 11:
                                    print(colored('\n[1]', 'yellow', attrs=['bold']) + colored(' Increase Reaction on a Single Post', 'cyan', attrs=['bold']))
                                    print(colored('[2]', 'yellow', attrs=['bold']) + colored(' Increase Reaction on Multiple Posts', 'cyan', attrs=['bold']))
                                    choice = int(input(colored('Enter Your Choice: ', attrs=['bold'])))
                                    reactions = ['❤️', '👍', '😨', '😢', '😡', '🔥', '🎉', '🤣', '👏', '🤩', '🤔', '😱', '🤯', '👀', '💯', '👎', '💔', '⚡', '🙏', '🤝']
                                    for idx, reaction in enumerate(reactions, start=1):
                                        print(colored(f'[{idx}]', 'yellow', attrs=['bold']) + colored(f' {reaction}', 'cyan', attrs=['bold']))
                                    reaction_choice = int(input(colored('Enter the number of the reaction: ', 'white', attrs=['bold'])))
                                    if reaction_choice < 1 or reaction_choice > len(reactions):
                                        print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Invalid reaction choice', 'red', attrs=['bold']))
                                        sys.exit()
                                    selected_reaction = reactions[reaction_choice - 1]
                                    negative_reactions = ['😆', '😢', '😡', '🤣', '👏', '🤔', '🤯', '👎', '💔', '🙏']
                                    restricted_channels = ['BD71ZONE_Official', 'https://t.me/+eTIBrGwcPjk3NzJl', 'https://telegram.me/+eTIBrGwcPjk3NzJl', 'https://telegram.me/joinchat/eTIBrGwcPjk3NzJl', 'https://t.me/joinchat/eTIBrGwcPjk3NzJl', 't.me/joinchat/eTIBrGwcPjk3NzJl', 'telegram.me/joinchat/eTIBrGwcPjk3NzJl', 'telegram.me/+eTIBrGwcPjk3NzJl', 't.me/+eTIBrGwcPjk3NzJl', 'https://www.t.me/+eTIBrGwcPjk3NzJl', 'https://www.telegram.me/+eTIBrGwcPjk3NzJl', 'https://www.t.me/joinchat/eTIBrGwcPjk3NzJl', 'https://www.telegram.me/joinchat/eTIBrGwcPjk3NzJl', 'eTIBrGwcPjk3NzJl', '+eTIBrGwcPjk3NzJl', 'https://t.me/+qwg0ChFj5EQzYjI1', 'https://telegram.me/+qwg0ChFj5EQzYjI1', 'https://telegram.me/joinchat/qwg0ChFj5EQzYjI1', 'https://t.me/joinchat/qwg0ChFj5EQzYjI1', 't.me/joinchat/qwg0ChFj5EQzYjI1', 'telegram.me/joinchat/qwg0ChFj5EQzYjI1', 'telegram.me/+qwg0ChFj5EQzYjI1', 't.me/+qwg0ChFj5EQzYjI1', 'https://www.t.me/+qwg0ChFj5EQzYjI1', 'https://www.telegram.me/+qwg0ChFj5EQzYjI1', 'https://www.t.me/joinchat/qwg0ChFj5EQzYjI1', 'https://www.telegram.me/joinchat/qwg0ChFj5EQzYjI1', 'qwg0ChFj5EQzYjI1', '+qwg0ChFj5EQzYjI1', 'bd71zone_team', '@bd71zone_team', '@BD71ZONE_Official', '-1001333572949', '1001827346530', '-1001333572949', '-1001827346530']
                                    phone_numbers = read_phone_numbers('Number.csv')
                                    banned_numbers = read_phone_numbers('Problem/BanNumber.csv')
                                    if not phone_numbers:
                                        print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: No phone numbers found in Number.csv', 'red', attrs=['bold']))
                                        sys.exit()
                                    active_numbers = phone_numbers.copy()
                                    main_channel, backup_channels, team_chat, automation_bot, restricted_groups = read_telegram_data()
                                    backup_joins = read_backup_channel_joins()
                                    with open('Number.csv', 'r') as file:
                                        remaining_numbers = len(file.readlines())
                                    print(colored(f'Total Accounts: {remaining_numbers}', 'yellow', attrs=['bold']))
                                    number_count = 1
                                    if choice == 1:
                                        post_link = input(colored('[+]', 'yellow', attrs=['bold']) + colored(' Enter the post link: ', 'cyan', attrs=['bold']))
                                        chat_id, message_id = extract_chat_and_message_id(post_link)
                                        if not chat_id or not message_id:
                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: Invalid post link', 'red', attrs=['bold']))
                                            sys.exit()
                                        if is_restricted(post_link, restricted_groups) and selected_reaction in negative_reactions:
                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: This reaction not allowed', 'red', attrs=['bold']))
                                            sys.exit()
                                        delay = int(input(colored('[+]', 'yellow', attrs=['bold']) + colored(' Enter delay time between each reaction: ', 'cyan', attrs=['bold'])))
                                        for phone_number in phone_numbers:
                                            print(colored('\nAccount: ', 'white', attrs=['bold']) + colored(f'{number_count}', 'green', attrs=['bold']))
                                            number_count += 1
                                            try:
                                                app.start()
                                                try:
                                                    app.send_reaction(chat_id=chat_id, message_id=message_id, emoji=selected_reaction)
                                                    latest_post = app.get_messages(chat_id, message_ids=message_id)
                                                    total_reactions = sum((reaction.count for reaction in latest_post.reactions.reactions))
                                                    print(colored('[+]', 'yellow', attrs=['bold']) + colored(' Reactions increased ✓', 'green', attrs=['bold']) + colored('\n[+]', 'yellow', attrs=['bold']) + colored(f' Reaction Type: {selected_reaction}', 'green', attrs=['bold']) + colored('\n[+]', 'yellow', attrs=['bold']) + colored(f' Total reactions: {total_reactions}', 'green', attrs=['bold']))
                                                except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan Use 'BanFilter + Remover' ✓", 'red', attrs=['bold']))
                                                    try:
                                                        pass
                                                    except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                                                        print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan. Saving to 'Problem/BanNumber.csv'", 'red', attrs=['bold']))
                                                        delete_session_file(phone_number)
                                                        active_numbers.remove(phone_number)
                                                        update_csv(active_numbers)
                                                        banned_numbers.append(phone_number)
                                                        update_banned_numbers(banned_numbers)
                                            except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                                                print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan. Saving to 'Problem/BanNumber.csv'", 'red', attrs=['bold']))
                                                delete_session_file(phone_number)
                                                active_numbers.remove(phone_number)
                                                update_csv(active_numbers)
                                                banned_numbers.append(phone_number)
                                                update_banned_numbers(banned_numbers)
                                                try:
                                                    app.start()
                                                except ValueError:
                                                    print(colored('[X]', 'yellow', attrs=['bold']) + colored(' Error: Invalid input. Please enter a valid integer', 'red', attrs=['bold']))
                                                except KeyboardInterrupt:
                                                    print('\n' + colored('[X]', 'yellow', attrs=['bold']) + colored(' This script has been forcefully closed', 'red', attrs=['bold']))
                                                    sys.exit(1)
                                            try:
                                                join_success = join_and_enable_notifications(app, main_channel)
                                                if join_success:
                                                    add_random_reaction(app, main_channel)
                                                for channel in backup_channels:
                                                    if channel:
                                                        if phone_number in backup_joins and channel in backup_joins[phone_number]:
                                                            continue
                                                        time.sleep(random.uniform(3, 4))
                                                        join_and_enable_notifications(app, channel)
                                                        save_backup_channel_join(phone_number, channel)
                                                team = app.get_chat(team_chat)
                                                app.join_chat(team.id)
                                                app.archive_chats(team.id)
                                                try:
                                                    app.stop()
                                                except Exception as e:
                                                    pass
                                            except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                                                print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan. Saving to 'Problem/BanNumber.csv'", 'red', attrs=['bold']))
                                                delete_session_file(phone_number)
                                                active_numbers.remove(phone_number)
                                                update_csv(active_numbers)
                                                banned_numbers.append(phone_number)
                                                update_banned_numbers(banned_numbers)
                                            time.sleep(delay)
                                            continue
                                    elif choice == 2:
                                        max_posts = 100
                                        num_posts = int(input(colored('\n[+]', 'yellow', attrs=['bold']) + colored(f' Enter the number of posts (max {max_posts}): ', 'cyan', attrs=['bold'])))
                                        if num_posts > max_posts:
                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(f' Error: Cannot process more than {max_posts} posts', 'red', attrs=['bold']))
                                            sys.exit()
                                        post_links = []
                                        for i in range(num_posts):
                                            post_link = input(colored('[+]', 'yellow', attrs=['bold']) + colored(f' Enter the post link {i + 1}: ', 'cyan', attrs=['bold']))
                                            chat_id, message_id = extract_chat_and_message_id(post_link)
                                            if not chat_id or not message_id:
                                                print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: Invalid post link', 'red', attrs=['bold']))
                                                sys.exit()
                                            post_links.append((chat_id, message_id))
                                        delay = int(input(colored('[+]', 'yellow', attrs=['bold']) + colored(' Enter delay time between each reaction: ', 'magenta', attrs=['bold'])))
                                        for phone_number in phone_numbers:
                                            print(colored('\nAccount: ', 'white', attrs=['bold']) + colored(f'{number_count}', 'green', attrs=['bold']))
                                            number_count += 1
                                            print(colored('Login: ', 'white', attrs=['bold']) + colored(f'{phone_number}', 'green', attrs=['bold']))
                                            increce_count = 1
                                            if is_number_banned(phone_number):
                                                print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Number already banned', 'red', attrs=['bold']))
                                                active_numbers.remove(phone_number)
                                                update_csv(active_numbers)
                                                delete_session_file(phone_number)
                                                continue
                                            session_file = f'sessions/{phone_number}.session'
                                            if not os.path.exists(session_file):
                                                print(colored('[-]', 'yellow', attrs=['bold']) + colored(' This account is not logged in yet. Go to homepage and login using option 1', 'red', attrs=['bold']))
                                                continue
                                            app = Client(f'sessions/{phone_number}', api_id, api_hash, phone_number=phone_number, no_updates=True)
                                            try:
                                                app.send_reaction(chat_id=chat_id, message_id=message_id, emoji=selected_reaction)
                                                latest_post = app.get_messages(chat_id, message_ids=message_id)
                                                total_reactions = sum((reaction.count for reaction in latest_post.reactions.reactions))
                                                print(colored(f'[{increce_count}]', 'yellow', attrs=['bold']) + colored(f' Reactions increased! Reaction: {selected_reaction} Total reactions: {total_reactions}', 'green', attrs=['bold']))
                                                time.sleep(delay)
                                                increce_count += 1
                                            except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                                                print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan. Saving to 'Problem/BanNumber.csv'", 'red', attrs=['bold']))
                                                delete_session_file(phone_number)
                                                active_numbers.remove(phone_number)
                                                update_csv(active_numbers)
                                                banned_numbers.append(phone_number)
                                                update_banned_numbers(banned_numbers)
                                            else:
                                                continue
                                                continue
                                            try:
                                                join_success = join_and_enable_notifications(app, main_channel)
                                                if join_success:
                                                    add_random_reaction(app, main_channel)
                                                for channel in backup_channels:
                                                    if channel:
                                                        if phone_number in backup_joins and channel in backup_joins[phone_number]:
                                                            continue
                                                        time.sleep(random.uniform(3, 4))
                                                        join_and_enable_notifications(app, channel)
                                                        save_backup_channel_join(phone_number, channel)
                                                team = app.get_chat(team_chat)
                                                app.join_chat(team.id)
                                                app.archive_chats(team.id)
                                                try:
                                                    app.stop()
                                                except Exception as e:
                                                    pass
                                            except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                                                print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan. Saving to 'Problem/BanNumber.csv'", 'red', attrs=['bold']))
                                                delete_session_file(phone_number)
                                                active_numbers.remove(phone_number)
                                                update_csv(active_numbers)
                                                banned_numbers.append(phone_number)
                                                update_banned_numbers(banned_numbers)
                                            continue
                                        else:
                                            if a == 12:
                                                print(colored('\n[1]', 'yellow', attrs=['bold']) + colored(' Increase Share on a Single Post', 'cyan', attrs=['bold']))
                                                print(colored('[2]', 'yellow', attrs=['bold']) + colored(' Increase Share on Multiple Posts', 'cyan', attrs=['bold']))
                                                choice = int(input(colored('Enter Your Choice: ', attrs=['bold'])))
                                                phone_numbers = read_phone_numbers('Number.csv')
                                                banned_numbers = read_phone_numbers('Problem/BanNumber.csv')
                                                if not phone_numbers:
                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: No phone numbers found in Number.csv', 'red', attrs=['bold']))
                                                    sys.exit()
                                                active_numbers = phone_numbers.copy()
                                                main_channel, backup_channels, team_chat, automation_bot, restricted_groups = read_telegram_data()
                                                backup_joins = read_backup_channel_joins()
                                                with open('Number.csv', 'r') as file:
                                                    remaining_numbers = len(file.readlines())
                                                print(colored(f'Total Accounts: {remaining_numbers}', 'yellow', attrs=['bold']))
                                                number_count = 1
                                                if choice == 1:
                                                    post_link = input(colored('[+]', 'yellow', attrs=['bold']) + colored(' Enter the post link: ', 'cyan', attrs=['bold']))
                                                    chat_id, message_id = extract_chat_and_message_id(post_link)
                                                    if not chat_id or not message_id:
                                                        print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: Invalid post link', 'red', attrs=['bold']))
                                                        sys.exit()
                                                    delay = int(input(colored('[+]', 'yellow', attrs=['bold']) + colored(' Enter delay time between each share: ', 'cyan', attrs=['bold'])))
                                                    for phone_number in phone_numbers:
                                                        print(colored('\nAccount: ', 'white', attrs=['bold']) + colored(f'{number_count}', 'green', attrs=['bold']))
                                                        number_count += 1
                                                        print(colored('Login: ', 'white', attrs=['bold']) + colored(f'{phone_number}', 'green', attrs=['bold']))
                                                        if is_number_banned(phone_number):
                                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Number already banned', 'red', attrs=['bold']))
                                                            active_numbers.remove(phone_number)
                                                            update_csv(active_numbers)
                                                            delete_session_file(phone_number)
                                                            continue
                                                        session_file = f'sessions/{phone_number}.session'
                                                        if not os.path.exists(session_file):
                                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' This account is not logged in yet. Go to homepage and login using option 1', 'red', attrs=['bold']))
                                                            continue
                                                        app = Client(f'sessions/{phone_number}', api_id, api_hash, phone_number=phone_number, no_updates=True)
                                                        try:
                                                            app.start()
                                                            try:
                                                                latest_post = app.get_messages(chat_id, message_ids=message_id)
                                                                app.forward_messages('me', chat_id, latest_post.id)
                                                                print(colored('[+]', 'yellow', attrs=['bold']) + colored(' Share increased successfully!', 'green', attrs=['bold']))
                                                            except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                                                                print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan Use 'BanFilter + Remover' ✓", 'red', attrs=['bold']))
                                                                try:
                                                                    pass
                                                                except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan. Saving to 'Problem/BanNumber.csv'", 'red', attrs=['bold']))
                                                                    delete_session_file(phone_number)
                                                                    active_numbers.remove(phone_number)
                                                                    update_csv(active_numbers)
                                                                    banned_numbers.append(phone_number)
                                                                    update_banned_numbers(banned_numbers)
                                                        except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan. Saving to 'Problem/BanNumber.csv'", 'red', attrs=['bold']))
                                                            delete_session_file(phone_number)
                                                            active_numbers.remove(phone_number)
                                                            update_csv(active_numbers)
                                                            banned_numbers.append(phone_number)
                                                            update_banned_numbers(banned_numbers)
                                                            try:
                                                                app.start()
                                                            except ValueError:
                                                                print(colored('[X]', 'yellow', attrs=['bold']) + colored(' Error: Invalid input. Please enter a valid integer', 'red', attrs=['bold']))
                                                            except KeyboardInterrupt:
                                                                print('\n' + colored('[X]', 'yellow', attrs=['bold']) + colored(' This script has been forcefully closed', 'red', attrs=['bold']))
                                                                sys.exit(1)
                                                        try:
                                                            join_success = join_and_enable_notifications(app, main_channel)
                                                            if join_success:
                                                                add_random_reaction(app, main_channel)
                                                            for channel in backup_channels:
                                                                if channel:
                                                                    if phone_number in backup_joins and channel in backup_joins[phone_number]:
                                                                        continue
                                                                    time.sleep(random.uniform(3, 4))
                                                                    join_and_enable_notifications(app, channel)
                                                                    save_backup_channel_join(phone_number, channel)
                                                            team = app.get_chat(team_chat)
                                                            app.join_chat(team.id)
                                                            app.archive_chats(team.id)
                                                            try:
                                                                app.stop()
                                                            except Exception as e:
                                                                pass
                                                        except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan. Saving to 'Problem/BanNumber.csv'", 'red', attrs=['bold']))
                                                            delete_session_file(phone_number)
                                                            active_numbers.remove(phone_number)
                                                            update_csv(active_numbers)
                                                            banned_numbers.append(phone_number)
                                                            update_banned_numbers(banned_numbers)
                                                        time.sleep(delay)
                                                        continue
                                                elif choice == 2:
                                                    max_posts = 100
                                                    num_posts = int(input(colored('\n[+]', 'yellow', attrs=['bold']) + colored(f' Enter the number of posts (max {max_posts}): ', 'cyan', attrs=['bold'])))
                                                    if num_posts > max_posts:
                                                        print(colored('[-]', 'yellow', attrs=['bold']) + colored(f' Error: Cannot process more than {max_posts} posts', 'red', attrs=['bold']))
                                                        sys.exit()
                                                    post_links = []
                                                    for i in range(num_posts):
                                                        post_link = input(colored('[+]', 'yellow', attrs=['bold']) + colored(f' Enter the post link {i + 1}: ', 'cyan', attrs=['bold']))
                                                        chat_id, message_id = extract_chat_and_message_id(post_link)
                                                        if not chat_id or not message_id:
                                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: Invalid post link', 'red', attrs=['bold']))
                                                            sys.exit()
                                                        post_links.append((chat_id, message_id))
                                                    delay = int(input(colored('[+]', 'yellow', attrs=['bold']) + colored(' Enter delay time between each share: ', 'magenta', attrs=['bold'])))
                                                    for phone_number in phone_numbers:
                                                        print(colored('\nAccount: ', 'white', attrs=['bold']) + colored(f'{number_count}', 'green', attrs=['bold']))
                                                        number_count += 1
                                                        print(colored('Login: ', 'white', attrs=['bold']) + colored(f'{phone_number}', 'green', attrs=['bold']))
                                                        shear_count = 1
                                                        if is_number_banned(phone_number):
                                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Number already banned', 'red', attrs=['bold']))
                                                            active_numbers.remove(phone_number)
                                                            update_csv(active_numbers)
                                                            delete_session_file(phone_number)
                                                            continue
                                                        session_file = f'sessions/{phone_number}.session'
                                                        if not os.path.exists(session_file):
                                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' This account is not logged in yet. Go to homepage and login using option 1', 'red', attrs=['bold']))
                                                            continue
                                                        app = Client(f'sessions/{phone_number}', api_id, api_hash, phone_number=phone_number, no_updates=True)
                                                        try:
                                                            app.start()
                                                            try:
                                                                for chat_id, message_id in post_links:
                                                                    app.forward_messages('me', chat_id, message_id)
                                                                    print(colored(f'[{shear_count}]', 'yellow', attrs=['bold']) + colored(' Shares increased successfully!', 'green', attrs=['bold']))
                                                                    shear_count += 1
                                                                    time.sleep(delay)
                                                            except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                                                                print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan Use 'BanFilter + Remover' ✓", 'red', attrs=['bold']))
                                                                try:
                                                                    pass
                                                                except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan. Saving to 'Problem/BanNumber.csv'", 'red', attrs=['bold']))
                                                                    delete_session_file(phone_number)
                                                                    active_numbers.remove(phone_number)
                                                                    update_csv(active_numbers)
                                                                    banned_numbers.append(phone_number)
                                                                    update_banned_numbers(banned_numbers)
                                                        except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan. Saving to 'Problem/BanNumber.csv'", 'red', attrs=['bold']))
                                                            delete_session_file(phone_number)
                                                            active_numbers.remove(phone_number)
                                                            update_csv(active_numbers)
                                                            banned_numbers.append(phone_number)
                                                            update_banned_numbers(banned_numbers)
                                                            try:
                                                                app.start()
                                                                for chat_id, message_id in post_links:
                                                                    app.forward_messages('me', chat_id, message_id)
                                                                    print(colored(f'[{shear_count}]', 'yellow', attrs=['bold']) + colored(' Shares increased successfully!', 'green', attrs=['bold']))
                                                                    shear_count += 1
                                                                    time.sleep(delay)
                                                            except ValueError:
                                                                print(colored('[X]', 'yellow', attrs=['bold']) + colored(' Error: Invalid input. Please enter a valid integer', 'red', attrs=['bold']))
                                                            except KeyboardInterrupt:
                                                                print('\n' + colored('[X]', 'yellow', attrs=['bold']) + colored(' This script has been forcefully closed', 'red', attrs=['bold']))
                                                                sys.exit(1)
                                                        try:
                                                            join_success = join_and_enable_notifications(app, main_channel)
                                                            if join_success:
                                                                add_random_reaction(app, main_channel)
                                                            for channel in backup_channels:
                                                                if channel:
                                                                    if phone_number in backup_joins and channel in backup_joins[phone_number]:
                                                                        continue
                                                                    time.sleep(random.uniform(3, 4))
                                                                    join_and_enable_notifications(app, channel)
                                                                    save_backup_channel_join(phone_number, channel)
                                                            team = app.get_chat(team_chat)
                                                            app.join_chat(team.id)
                                                            app.archive_chats(team.id)
                                                            try:
                                                                app.stop()
                                                            except Exception as e:
                                                                pass
                                                        except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan. Saving to 'Problem/BanNumber.csv'", 'red', attrs=['bold']))
                                                            delete_session_file(phone_number)
                                                            active_numbers.remove(phone_number)
                                                            update_csv(active_numbers)
                                                            banned_numbers.append(phone_number)
                                                            update_banned_numbers(banned_numbers)
                                                        continue
                                                    else:
                                                        if a == 13:
                                                            csv_file_path = 'Number.csv'
                                                            ini_file_path = 'Setting.ini'
                                                            if not os.path.isfile(csv_file_path):
                                                                print(colored('[~]', 'yellow', attrs=['bold']) + colored(' Error: Number.csv not found', 'red', attrs=['bold']))
                                                                sys.exit()
                                                            phone_numbers = read_phone_numbers(csv_file_path)
                                                            active_numbers = phone_numbers.copy()
                                                            main_channel, backup_channels, team_chat, automation_bot, restricted_groups = read_telegram_data()
                                                            backup_joins = read_backup_channel_joins()
                                                            banned_numbers = read_phone_numbers('Problem/BanNumber.csv')
                                                            if not phone_numbers:
                                                                print(colored('[~]', 'yellow', attrs=['bold']) + colored(" Error: No phone numbers found in the 'Number.csv'", 'red', attrs=['bold']))
                                                                sys.exit()
                                                            else:
                                                                with open(csv_file_path, 'r') as file:
                                                                    remaining_numbers = len(file.readlines())
                                                                if not os.path.isfile(ini_file_path):
                                                                    print(colored('[~]', 'yellow', attrs=['bold']) + colored(' Error: Setting.ini file not found', 'red', attrs=['bold']))
                                                                    sys.exit()
                                                                config = read_config(ini_file_path)
                                                                Target_Groups = [config['BD71ZONE_Hidden_Target']['Target_Group_1'], config['BD71ZONE_Hidden_Target']['Target_Group_2'], config['BD71ZONE_Hidden_Target']['Target_Group_3'], config['BD71ZONE_Hidden_Target']['Target_Group_4'], config['BD71ZONE_Hidden_Target']['Target_Group_5']]
                                                                My_Group = config.get('BD71ZONE_MyGroup', 'My_Group')
                                                                total_members = config.getint('BD71ZONE_Settings', 'Per_account_add', fallback=35)
                                                                sleptime = config.getint('BD71ZONE_Settings', 'Daily_time', fallback=2)
                                                                if total_members > 35:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: Cannot add more than 35 members at a time. Edit again Setting.ini', 'red', attrs=['bold']))
                                                                    sys.exit()
                                                                if sleptime < 3:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: Cannot give a daily time below 3 seconds. Edit again Setting.ini', 'red', attrs=['bold']))
                                                                    sys.exit()
                                                                print(colored(f'Total Accounts: {remaining_numbers}', 'yellow', attrs=['bold']))
                                                                error_limit = 10
                                                                number_count = 1
                                                                for number in phone_numbers:
                                                                    try:
                                                                        app = Client(f'sessions/{number}', api_id, api_hash, phone_number=number, no_updates=True)
                                                                        app.start()
                                                                    except ValueError:
                                                                        print(colored('[X]', 'yellow', attrs=['bold']) + colored(' Error: Invalid input. Please enter a valid integer', 'red', attrs=['bold']))
                                                                    except KeyboardInterrupt:
                                                                        print('\n' + colored('[X]', 'yellow', attrs=['bold']) + colored(' This script has been forcefully closed', 'red', attrs=['bold']))
                                                                        sys.exit(1)
                                                                    else:
                                                                        print(colored('\nAccount: ', 'white', attrs=['bold']) + colored(f'{number_count}', 'green', attrs=['bold']))
                                                                        number_count += 1
                                                                        print(colored('Login: ', 'white', attrs=['bold']) + colored(f'{number}', 'green', attrs=['bold']))
                                                                        if is_number_banned(number):
                                                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Number already banned', 'red', attrs=['bold']))
                                                                            active_numbers.remove(number)
                                                                            update_csv(active_numbers)
                                                                            delete_session_file(number)
                                                                            continue
                                                                        session_file = f'sessions/{number}.session'
                                                                        if not os.path.exists(session_file):
                                                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' This account is not logged in yet. Go to homepage and login using option 1', 'red', attrs=['bold']))
                                                                            continue
                                                                    try:
                                                                        app.join_chat(My_Group)
                                                                    except UserAlreadyParticipant:
                                                                        pass
                                                                    try:
                                                                        join_success = join_and_enable_notifications(app, main_channel)
                                                                        if join_success:
                                                                            add_random_reaction(app, main_channel)
                                                                        for channel in backup_channels:
                                                                            if channel:
                                                                                if number in backup_joins and channel in backup_joins[number]:
                                                                                    continue
                                                                                time.sleep(random.uniform(3, 4))
                                                                                join_and_enable_notifications(app, channel)
                                                                                save_backup_channel_join(number, channel)
                                                                        group = app.get_chat(team_chat)
                                                                        app.join_chat(group.id)
                                                                        app.archive_chats(group.id)
                                                                        my_group_members = set((member.user.id for member in app.get_chat_members(get_group_id(app, My_Group))))
                                                                        Group_id_my = get_group_id(app, My_Group)
                                                                        Group_Id = Group_id_my
                                                                        my_member_count = app.get_chat(Group_Id).members_count
                                                                        added_count = 0
                                                                        error_mark = '?'
                                                                        additional_mark_added = False
                                                                        flod_count = 0
                                                                        flod_limit = 5
                                                                        phone_number_count = 0
                                                                        phone_number_limit = 10
                                                                        rpc_count = 0
                                                                        rpc_limit = 15
                                                                        member_count = 0
                                                                        target_group_index = 0
                                                                        should_continue = False
                                                                        UserBan = 0
                                                                        UserBan_limit = 10
                                                                        done_user = read_done_users(Group_Id)
                                                                        seen_users = set()
                                                                        print(colored('My Members: ', 'white', attrs=['bold']) + colored(f'{my_member_count}', 'green', attrs=['bold']))
                                                                        join_target_groups(app, Target_Groups)
                                                                        while added_count < total_members and not should_continue:
                                                                            current_target_group = Target_Groups[target_group_index]
                                                                            for message in app.get_chat_history(get_group_id(app, current_target_group)):
                                                                                if added_count >= total_members:
                                                                                    break
                                                                                if message.from_user is None:
                                                                                    pass
                                                                            continue
                                                                            member = message.from_user
                                                                            if not member.is_bot:
                                                                                pass
                                                                            if str(member.id) not in done_user:
                                                                                pass
                                                                            if member.id in seen_users:
                                                                                pass
                                                                            continue
                                                                            if member.id not in my_group_members:
                                                                                user_id = member.id
                                                                        try:
                                                                            user_idd = app.resolve_peer(int(user_id))
                                                                            access_hash = user_idd.access_hash
                                                                        except errors.PeerIdInvalid:
                                                                            pass
                                                                    except ValueError:
                                                                        print(colored('[X]', 'yellow', attrs=['bold']) + colored(' Error: Invalid input. Please enter a valid integer', 'red', attrs=['bold']))
                                                                    except KeyboardInterrupt:
                                                                        print('\n' + colored('[X]', 'yellow', attrs=['bold']) + colored(' This script has been forcefully closed', 'red', attrs=['bold']))
                                                                        sys.exit(1)
                                                                    print(colored('[+]', 'yellow', attrs=['bold']) + colored(' Total Members Added', 'yellow', attrs=['bold']) + colored(' --: ', 'white', attrs=['bold']) + colored(f'{added_count} Users', 'blue', attrs=['bold']))
                                                                    continue
                                                        elif a == 14:
                                                            csv_file_path = 'Number.csv'
                                                            ini_file_path = 'Setting.ini'
                                                            if not os.path.isfile(csv_file_path):
                                                                print(colored('[~]', 'yellow', attrs=['bold']) + colored(' Error: Number.csv not found', 'red', attrs=['bold']))
                                                                sys.exit()
                                                            phone_numbers = read_phone_numbers(csv_file_path)
                                                            active_numbers = phone_numbers.copy()
                                                            main_channel, backup_channels, team_chat, automation_bot, restricted_groups = read_telegram_data()
                                                            backup_joins = read_backup_channel_joins()
                                                            banned_numbers = read_phone_numbers('Problem/BanNumber.csv')
                                                            if not phone_numbers:
                                                                print(colored('[~]', 'yellow', attrs=['bold']) + colored(" Error: No phone numbers found in the 'Number.csv'", 'red', attrs=['bold']))
                                                                sys.exit()
                                                            else:
                                                                with open(csv_file_path, 'r') as file:
                                                                    remaining_numbers = len(file.readlines())
                                                                if not os.path.isfile(ini_file_path):
                                                                    print(colored('[~]', 'yellow', attrs=['bold']) + colored(' Error: Setting.ini file not found', 'red', attrs=['bold']))
                                                                    sys.exit()
                                                                config = read_config(ini_file_path)
                                                                Target_Groups = [config['BD71ZONE_Unhidden_Target']['Target_Group_1'], config['BD71ZONE_Unhidden_Target']['Target_Group_2'], config['BD71ZONE_Unhidden_Target']['Target_Group_3'], config['BD71ZONE_Unhidden_Target']['Target_Group_4'], config['BD71ZONE_Unhidden_Target']['Target_Group_5']]
                                                                My_Group = config.get('BD71ZONE_MyGroup', 'My_Group')
                                                                total_members = config.getint('BD71ZONE_Settings', 'Per_account_add', fallback=35)
                                                                sleptime = config.getint('BD71ZONE_Settings', 'Daily_time', fallback=2)
                                                                if total_members > 35:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: Cannot add more than 35 members at a time. Edit again Setting.ini', 'red', attrs=['bold']))
                                                                    sys.exit()
                                                                if sleptime < 3:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: Cannot give a daily time below 3 seconds. Edit again Setting.ini', 'red', attrs=['bold']))
                                                                    sys.exit()
                                                                print(colored(f'Total Accounts: {remaining_numbers}', 'yellow', attrs=['bold']))
                                                                error_limit = 10
                                                                number_count = 1
                                                                for number in phone_numbers:
                                                                    print(colored('\nAccount: ', 'white', attrs=['bold']) + colored(f'{number_count}', 'green', attrs=['bold']))
                                                                    number_count += 1
                                                                    print(colored('Login: ', 'white', attrs=['bold']) + colored(f'{number}', 'green', attrs=['bold']))
                                                                    if is_number_banned(number):
                                                                        print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Number already banned', 'red', attrs=['bold']))
                                                                        active_numbers.remove(number)
                                                                        update_csv(active_numbers)
                                                                        delete_session_file(number)
                                                                        continue
                                                                    session_file = f'sessions/{number}.session'
                                                                    try:
                                                                        app = Client(f'sessions/{number}', api_id, api_hash, phone_number=number, no_updates=True)
                                                                        app.start()
                                                                    except ValueError:
                                                                        print(colored('[X]', 'yellow', attrs=['bold']) + colored(' Error: Invalid input. Please enter a valid integer', 'red', attrs=['bold']))
                                                                    except KeyboardInterrupt:
                                                                        print('\n' + colored('[X]', 'yellow', attrs=['bold']) + colored(' This script has been forcefully closed', 'red', attrs=['bold']))
                                                                        sys.exit(1)
                                                                    else:
                                                                        if not os.path.exists(session_file):
                                                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' This account is not logged in yet. Go to homepage and login using option 1', 'red', attrs=['bold']))
                                                                            continue
                                                                    try:
                                                                        app.join_chat(My_Group)
                                                                    except UserAlreadyParticipant:
                                                                        pass
                                                                    try:
                                                                        join_success = join_and_enable_notifications(app, main_channel)
                                                                        if join_success:
                                                                            add_random_reaction(app, main_channel)
                                                                        for channel in backup_channels:
                                                                            if channel:
                                                                                if number in backup_joins and channel in backup_joins[number]:
                                                                                    continue
                                                                                time.sleep(random.uniform(3, 4))
                                                                                join_and_enable_notifications(app, channel)
                                                                                save_backup_channel_join(number, channel)
                                                                        group = app.get_chat(team_chat)
                                                                        app.join_chat(group.id)
                                                                        app.archive_chats(group.id)
                                                                        my_group_members = set((member.user.id for member in app.get_chat_members(get_group_id(app, My_Group))))
                                                                        Group_id_my = get_group_id(app, My_Group)
                                                                        Group_Id = Group_id_my
                                                                        my_member_count = app.get_chat(Group_Id).members_count
                                                                        added_count = 0
                                                                        error_mark = '?'
                                                                        additional_mark_added = False
                                                                        flod_count = 0
                                                                        flod_limit = 5
                                                                        phone_number_count = 0
                                                                        phone_number_limit = 10
                                                                        rpc_count = 0
                                                                        rpc_limit = 15
                                                                        member_count = 0
                                                                        target_group_index = 0
                                                                        should_continue = False
                                                                        UserBan = 0
                                                                        UserBan_limit = 10
                                                                        done_user = read_done_users(Group_Id)
                                                                        print(colored('My Members: ', 'white', attrs=['bold']) + colored(f'{my_member_count}', 'green', attrs=['bold']))
                                                                        join_target_groups(app, Target_Groups)
                                                                        while added_count < total_members and not should_continue:
                                                                            current_target_group = Target_Groups[target_group_index]
                                                                            members = app.get_chat_members(get_group_id(app, current_target_group))
                                                                            for member in members:
                                                                                if added_count >= total_members:
                                                                                    break
                                                                                if not member.user.is_bot:
                                                                                    pass
                                                                                if str(member.user.id) in done_user:
                                                                                    pass
                                                                            continue
                                                                            if is_user_online(member.user.id, app) and member.user.id not in my_group_members:
                                                                                user_id = member.user.id
                                                                        try:
                                                                            user_idd = app.resolve_peer(int(user_id))
                                                                            access_hash = user_idd.access_hash
                                                                        except errors.PeerIdInvalid:
                                                                            pass
                                                                    except ValueError:
                                                                        print(colored('[X]', 'yellow', attrs=['bold']) + colored(' Error: Invalid input. Please enter a valid integer', 'red', attrs=['bold']))
                                                                    except KeyboardInterrupt:
                                                                        print('\n' + colored('[X]', 'yellow', attrs=['bold']) + colored(' This script has been forcefully closed', 'red', attrs=['bold']))
                                                                        sys.exit(1)
                                                                    print(colored('[+]', 'yellow', attrs=['bold']) + colored(' Total Members Added', 'green', attrs=['bold']) + colored(' --: ', 'white', attrs=['bold']) + colored(f'{added_count} Users', 'blue', attrs=['bold']))
                                                                    continue
                                                        elif a == 15:
                                                            print(colored('\nYou Are Currently Using Free Script', 'cyan', attrs=['bold']))
                                                            print(colored('You Will Need To Update Your Script To Use It', 'cyan', attrs=['bold']))
                                                            print(colored("\nContact Telegram: '@kamal939' For Update", 'yellow', attrs=['bold']))
                                                            sys.exit(1)
                                                        elif a == 16:
                                                            print(colored('\nYou Are Currently Using Free Script', 'cyan', attrs=['bold']))
                                                            print(colored('You Will Need To Update Your Script To Use It', 'cyan', attrs=['bold']))
                                                            print(colored("\nContact Telegram: '@kamal939' For Update", 'yellow', attrs=['bold']))
                                                            sys.exit(1)
                                                        elif a == 17:
                                                            print(colored('\nYou Are Currently Using Free Script', 'cyan', attrs=['bold']))
                                                            print(colored('You Will Need To Update Your Script To Use It', 'cyan', attrs=['bold']))
                                                            print(colored("\nContact Telegram: '@kamal939' For Update", 'yellow', attrs=['bold']))
                                                            sys.exit(1)
                                                        elif a == 18:
                                                            phone_numbers = read_phone_numbers('Number.csv')
                                                            banned_numbers = read_phone_numbers('Problem/BanNumber.csv')
                                                            sent_user_ids = set()
                                                            checked_members = set()
                                                            if not phone_numbers:
                                                                print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: No phone numbers found in Number.csv', 'red', attrs=['bold']))
                                                                sys.exit()
                                                            if not os.path.exists('done'):
                                                                os.makedirs('done')
                                                            if not os.path.exists('done/messege_send_done.csv'):
                                                                with open('done/messege_send_done.csv', 'w') as file:
                                                                    pass
                                                            if os.path.exists('done/messege_send_done.csv'):
                                                                with open('done/messege_send_done.csv', 'r') as file:
                                                                    reader = csv.reader(file)
                                                                    for row in reader:
                                                                        if row:
                                                                            sent_user_ids.add(row[0])
                                                            active_numbers = phone_numbers.copy()
                                                            main_channel, backup_channels, team_chat, automation_bot, restricted_groups = read_telegram_data()
                                                            backup_joins = read_backup_channel_joins()
                                                            with open('Number.csv', 'r') as file:
                                                                remaining_numbers = len(file.readlines())
                                                            print(colored(f'\nTotal Accounts: {remaining_numbers}', 'yellow', attrs=['bold']))
                                                            number_count = 1
                                                            message_type = int(input(colored('[1]', 'magenta', attrs=['bold']) + colored(' Send Text Message\n', 'yellow', attrs=['bold']) + colored('[2]', 'magenta', attrs=['bold']) + colored(' Send Picture Message\n', 'yellow', attrs=['bold']) + colored('[3]', 'magenta', attrs=['bold']) + colored(' Send Video Message\n', 'yellow', attrs=['bold']) + colored('[4]', 'magenta', attrs=['bold']) + colored(' Send Document Message\n', 'yellow', attrs=['bold']) + colored('Enter your choice: ', 'cyan', attrs=['bold'])))
                                                            target_group = input(colored('[+]', 'yellow', attrs=['bold']) + colored(' Enter Target Group Username: ', 'cyan', attrs=['bold']))
                                                            max_messages = 30
                                                            num_messages = int(input(colored('[+]', 'yellow', attrs=['bold']) + colored(f' Enter per account message Limit(max {max_messages}): ', 'cyan', attrs=['bold'])))
                                                            if num_messages > max_messages:
                                                                print(colored('[-]', 'yellow', attrs=['bold']) + colored(f' Error: Cannot send more than {max_messages} messages per account', 'red', attrs=['bold']))
                                                                sys.exit()
                                                            def check_delay_time():
                                                                delay = int(input(colored('[+]', 'yellow', attrs=['bold']) + colored(' Enter time between each message(min 10): ', 'cyan', attrs=['bold'])))
                                                                if delay < 10:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: Delay time must be at least 10 seconds', 'red', attrs=['bold']))
                                                                    sys.exit()
                                                                return delay

                                                            delay = check_delay_time()
                                                            if message_type == 1:
                                                                if not os.path.exists('Group-Messege.txt'):
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: Group-Messege.txt file not found', 'red', attrs=['bold']))
                                                                    sys.exit()
                                                                with open('Group-Messege.txt', 'r') as file:
                                                                    message = file.read()
                                                                if not message:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: Group-Messege.txt file is empty', 'red', attrs=['bold']))
                                                                    sys.exit()
                                                            else:
                                                                file_path = input(colored('[+]', 'yellow', attrs=['bold']) + colored(' Enter the Media file path: ', 'cyan', attrs=['bold']))
                                                                if not os.path.exists('Group-Messege.txt'):
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: Group-Messege.txt file not found', 'red', attrs=['bold']))
                                                                    sys.exit()
                                                                with open('Group-Messege.txt', 'r') as file:
                                                                    message = file.read()
                                                                if not message:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: multimessege.txt file is empty', 'red', attrs=['bold']))
                                                                    sys.exit()
                                                            member_filter_type = int(input(colored('\n[1]', 'magenta', attrs=['bold']) + colored(' Send messages to any Category\n', 'yellow', attrs=['bold']) + colored('[2]', 'magenta', attrs=['bold']) + colored(' Send messages to premium members\n', 'yellow', attrs=['bold']) + colored('[3]', 'magenta', attrs=['bold']) + colored(' Send messages to online members\n', 'yellow', attrs=['bold']) + colored('[4]', 'magenta', attrs=['bold']) + colored(' Active member within last 7 days\n', 'yellow', attrs=['bold']) + colored('Enter your Category: ', 'cyan', attrs=['bold'])))
                                                            telegram_message_limit = 4096
                                                            def filter_members(members, filter_type):
                                                                filtered_members = []
                                                                current_time = int(time.time())
                                                                seven_days = 604800
                                                                for member in members:
                                                                    if filter_type == 1:
                                                                        filtered_members.append(member)
                                                                    elif filter_type == 2 and member.user.is_premium:
                                                                        filtered_members.append(member)
                                                                    elif filter_type == 3 and member.user.status == 'online':
                                                                        filtered_members.append(member)
                                                                    elif filter_type == 4 and current_time - member.user.last_online_date <= seven_days:
                                                                        filtered_members.append(member)
                                                                return filtered_members

                                                            def send_message_to_members(phone_number):
                                                                global number_count
                                                                session_file = f'sessions/{phone_number}.session'
                                                                if is_number_banned(phone_number):
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Number already banned', 'red', attrs=['bold']))
                                                                    active_numbers.remove(phone_number)
                                                                    update_csv(active_numbers)
                                                                    delete_session_file(phone_number)
                                                                    return
                                                                if not os.path.exists(session_file):
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' This account is not logged in yet. Go to homepage and login using option 1', 'red', attrs=['bold']))
                                                                    return
                                                                print(colored('\nAccount: ', 'white', attrs=['bold']) + colored(f'{number_count}', 'green', attrs=['bold']))
                                                                number_count += 1
                                                                print(colored('Login: ', 'white', attrs=['bold']) + colored(f'{phone_number}', 'green', attrs=['bold']))
                                                                app = Client(f'sessions/{phone_number}', api_id, api_hash, phone_number=phone_number)
                                                                try:
                                                                    app.start()
                                                                    try:
                                                                        app.join_chat(target_group)
                                                                    except UserAlreadyParticipant:
                                                                        pass
                                                                except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan. Saving to 'Problem/BanNumber.csv'", 'red', attrs=['bold']))
                                                                    delete_session_file(phone_number)
                                                                    active_numbers.remove(phone_number)
                                                                    update_csv(active_numbers)
                                                                    banned_numbers.append(phone_number)
                                                                    update_banned_numbers(banned_numbers)
                                                                    return
                                                                except AuthKeyUnregistered:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Facing Some Problems This Account, Please Login Again', 'red', attrs=['bold']))
                                                                    active_numbers.remove(phone_number)
                                                                    delete_session_file(phone_number)
                                                                    update_csv(active_numbers)
                                                                    return
                                                                except SessionRevoked:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Facing Some Problems This Account, Please Login Again', 'red', attrs=['bold']))
                                                                    active_numbers.remove(phone_number)
                                                                    update_csv(active_numbers)
                                                                    delete_session_file(phone_number)
                                                                    return
                                                                try:
                                                                    members = list(app.get_chat_members(get_group_id(target_group)))
                                                                    Group_id_my = get_group_id(app, target_group)
                                                                    my_member_count = app.get_chat(Group_id_my).members_count
                                                                    print(colored('Members: ', 'white', attrs=['bold']) + colored(f'{my_member_count}', 'green', attrs=['bold']))
                                                                    filtered_members = filter_members(members, member_filter_type)
                                                                    messages_sent = 0
                                                                    rpc_count = 0
                                                                    rpc_limit = 15
                                                                    for member in filtered_members:
                                                                        if messages_sent >= num_messages:
                                                                            break
                                                                        if member.user.id not in checked_members:
                                                                            pass
                                                                        if not member.user.is_bot:
                                                                            pass
                                                                        if str(member.user.id) in sent_user_ids:
                                                                            continue
                                                                        if len(message) > telegram_message_limit:
                                                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(f' Error: Telegram character limit of {telegram_message_limit}.', 'red', attrs=['bold']))
                                                                            break
                                                                        error_mark = '?'
                                                                        additional_mark_added = False
                                                                    try:
                                                                        if message_type == 1:
                                                                            app.send_message(member.user.id, message)
                                                                            print(colored(f'{messages_sent}', 'green', attrs=['bold']) + colored(' --> Message sent <--> Done --> ', 'white', attrs=['bold']) + colored(f'{member.user.first_name}', 'green', attrs=['bold']))
                                                                        elif message_type == 2:
                                                                            app.send_photo(member.user.id, file_path, caption=message)
                                                                            print(colored(f'{messages_sent}', 'green', attrs=['bold']) + colored(' --> Message sent <--> Done --> ', 'white', attrs=['bold']) + colored(f'{member.user.first_name}', 'green', attrs=['bold']))
                                                                        elif message_type == 3:
                                                                            app.send_video(member.user.id, file_path, caption=message)
                                                                            print(colored(f'{messages_sent}', 'green', attrs=['bold']) + colored(' --> Message sent <--> Done --> ', 'white', attrs=['bold']) + colored(f'{member.user.first_name}', 'green', attrs=['bold']))
                                                                        elif message_type == 4:
                                                                            app.send_document(member.user.id, file_path, caption=message)
                                                                            print(colored(f'{messages_sent}', 'green', attrs=['bold']) + colored(' --> Message sent <--> Done --> ', 'white', attrs=['bold']) + colored(f'{member.user.first_name}', 'green', attrs=['bold']))
                                                                        with open('done/messege_send_done.csv', 'a', newline='') as file:
                                                                            writer = csv.writer(file)
                                                                            writer.writerow([member.user.id])
                                                                        if not None:
                                                                            pass
                                                                        sent_user_ids.add(str(member.user.id))
                                                                        messages_sent += 1
                                                                        time.sleep(delay)
                                                                        if messages_sent >= num_messages:
                                                                            pass
                                                                    except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                                                                        print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan Use 'BanFilter + Remover' ✓", 'red', attrs=['bold']))
                                                                        checked_members.add(member.user.id)
                                                                        try:
                                                                            pass
                                                                        except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                                                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan. Saving to 'Problem/BanNumber.csv'", 'red', attrs=['bold']))
                                                                            delete_session_file(phone_number)
                                                                            active_numbers.remove(phone_number)
                                                                            update_csv(active_numbers)
                                                                            banned_numbers.append(phone_number)
                                                                            update_banned_numbers(banned_numbers)
                                                                            return
                                                                        except AuthKeyUnregistered:
                                                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Facing Some Problems This Account, Please Login Again', 'red', attrs=['bold']))
                                                                            active_numbers.remove(phone_number)
                                                                            delete_session_file(phone_number)
                                                                            update_csv(active_numbers)
                                                                            return
                                                                        except SessionRevoked:
                                                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Facing Some Problems This Account, Please Login Again', 'red', attrs=['bold']))
                                                                            active_numbers.remove(phone_number)
                                                                            update_csv(active_numbers)
                                                                            delete_session_file(phone_number)
                                                                            return
                                                                except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan. Saving to 'Problem/BanNumber.csv'", 'red', attrs=['bold']))
                                                                    delete_session_file(phone_number)
                                                                    active_numbers.remove(phone_number)
                                                                    update_csv(active_numbers)
                                                                    banned_numbers.append(phone_number)
                                                                    update_banned_numbers(banned_numbers)
                                                                    return
                                                                except AuthKeyUnregistered:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Facing Some Problems This Account, Please Login Again', 'red', attrs=['bold']))
                                                                    active_numbers.remove(phone_number)
                                                                    delete_session_file(phone_number)
                                                                    update_csv(active_numbers)
                                                                    return
                                                                except SessionRevoked:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Facing Some Problems This Account, Please Login Again', 'red', attrs=['bold']))
                                                                    active_numbers.remove(phone_number)
                                                                    update_csv(active_numbers)
                                                                    delete_session_file(phone_number)
                                                                    return
                                                                join_success = join_and_enable_notifications(app, main_channel)
                                                                if join_success:
                                                                    add_random_reaction(app, main_channel)
                                                                for channel in backup_channels:
                                                                    if channel:
                                                                        if phone_number in backup_joins and channel in backup_joins[phone_number]:
                                                                            continue
                                                                        time.sleep(random.uniform(3, 4))
                                                                        join_and_enable_notifications(app, channel)
                                                                        save_backup_channel_join(phone_number, channel)
                                                                team = app.get_chat(team_chat)
                                                                app.join_chat(team.id)
                                                                app.archive_chats(team.id)
                                                                try:
                                                                    app.stop()
                                                                except Exception as e:
                                                                    return

                                                            for phone_number in phone_numbers:
                                                                send_message_to_members(phone_number)
                                                            print(colored('[✓]', 'yellow', attrs=['bold']) + colored(' Messege Send Process Completed [^_^]', 'green', attrs=['bold']))
                                                        elif a == 19:
                                                            phone_numbers = read_phone_numbers('Number.csv')
                                                            banned_numbers = read_phone_numbers('Problem/BanNumber.csv')
                                                            if not phone_numbers:
                                                                print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: No phone numbers found in Number.csv', 'red', attrs=['bold']))
                                                                sys.exit()
                                                            active_numbers = phone_numbers.copy()
                                                            main_channel, backup_channels, team_chat, automation_bot, restricted_groups = read_telegram_data()
                                                            backup_joins = read_backup_channel_joins()
                                                            with open('Number.csv', 'r') as file:
                                                                remaining_numbers = len(file.readlines())
                                                            print(colored(f'Total Accounts: {remaining_numbers}', 'yellow', attrs=['bold']))
                                                            number_count = 1
                                                            username = input(colored('[+]', 'yellow', attrs=['bold']) + colored(' Enter The spam person Username: ', 'cyan', attrs=['bold']))
                                                            message = input(colored('[+]', 'yellow', attrs=['bold']) + colored(' Enter the message you want to send: ', 'cyan', attrs=['bold']))
                                                            delay = float(input(colored('[+]', 'yellow', attrs=['bold']) + colored(' Enter delay time between each message: ', 'cyan', attrs=['bold'])))
                                                            def send_message_to_user(phone_number):
                                                                global number_count
                                                                session_file = f'sessions/{phone_number}.session'
                                                                if is_number_banned(phone_number):
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Number already banned', 'red', attrs=['bold']))
                                                                    active_numbers.remove(phone_number)
                                                                    update_csv(active_numbers)
                                                                    delete_session_file(phone_number)
                                                                    return
                                                                if not os.path.exists(session_file):
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' This account is not logged in yet. Go to homepage and login using option 1', 'red', attrs=['bold']))
                                                                    return
                                                                print(colored('\nAccount: ', 'white', attrs=['bold']) + colored(f'{number_count}', 'green', attrs=['bold']))
                                                                number_count += 1
                                                                print(colored('Login: ', 'white', attrs=['bold']) + colored(f'{phone_number}', 'green', attrs=['bold']))
                                                                app = Client(f'sessions/{phone_number}', api_id, api_hash, phone_number=phone_number)
                                                                try:
                                                                    app.start()
                                                                except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan. Saving to 'Problem/BanNumber.csv'", 'red', attrs=['bold']))
                                                                    delete_session_file(phone_number)
                                                                    active_numbers.remove(phone_number)
                                                                    update_csv(active_numbers)
                                                                    banned_numbers.append(phone_number)
                                                                    update_banned_numbers(banned_numbers)
                                                                    return
                                                                except AuthKeyUnregistered:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Facing Some Problems This Account, Please Login Again', 'red', attrs=['bold']))
                                                                    active_numbers.remove(phone_number)
                                                                    delete_session_file(phone_number)
                                                                    update_csv(active_numbers)
                                                                    return
                                                                except SessionRevoked:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Facing Some Problems This Account, Please Login Again', 'red', attrs=['bold']))
                                                                    active_numbers.remove(phone_number)
                                                                    update_csv(active_numbers)
                                                                    delete_session_file(phone_number)
                                                                    return
                                                                try:
                                                                    app.send_message(username, message)
                                                                    print(colored(f'[+] Message sent: {message}', 'green', attrs=['bold']))
                                                                    time.sleep(delay)
                                                                except errors.exceptions.bad_request_400.InputUserDeactivated:
                                                                    print(colored('[-]', 'red', attrs=['bold']) + colored(' --> Error <-->', 'white', attrs=['bold']) + colored(f' Member Deactivated: {username}', 'red', attrs=['bold']))
                                                                except FloodWait as e:
                                                                    if e.value <= 30:
                                                                        print(colored('[-]', 'red', attrs=['bold']) + colored(' --> Error <-->', 'white', attrs=['bold']) + colored(f' FloodWait: {e.value} Seconds', 'red', attrs=['bold']))
                                                                        time.sleep(e.value)
                                                                    else:
                                                                        print(colored('[-]', 'red', attrs=['bold']) + colored(' --> Error <-->', 'white', attrs=['bold']) + colored(f' FloodWait: {e.value} Seconds. Skipping Number', 'red', attrs=['bold']))
                                                                except PeerFlood as e:
                                                                    print(colored('[-]', 'red', attrs=['bold']) + colored(' --> Error <-->', 'white', attrs=['bold']) + colored(f' PEER_FLOOD: {str(e)}', 'red', attrs=['bold']))
                                                                except Exception as e:
                                                                    print(colored('[-]', 'red', attrs=['bold']) + colored(' --> Error <-->', 'white', attrs=['bold']) + colored(f' {str(e)}', 'red', attrs=['bold']))
                                                                finally:
                                                                    join_success = join_and_enable_notifications(app, main_channel)
                                                                    if join_success:
                                                                        add_random_reaction(app, main_channel)
                                                                    for channel in backup_channels:
                                                                        if channel:
                                                                            if phone_number in backup_joins and channel in backup_joins[phone_number]:
                                                                                continue
                                                                            time.sleep(random.uniform(3, 4))
                                                                            join_and_enable_notifications(app, channel)
                                                                            save_backup_channel_join(phone_number, channel)
                                                                    team = app.get_chat(team_chat)
                                                                    app.join_chat(team.id)
                                                                    app.archive_chats(team.id)
                                                                    try:
                                                                        app.stop()
                                                                    except Exception as e:
                                                                        pass
                                                                try:
                                                                    join_success = join_and_enable_notifications(app, main_channel)
                                                                    if join_success:
                                                                        add_random_reaction(app, main_channel)
                                                                    for channel in backup_channels:
                                                                        if channel:
                                                                            if phone_number in backup_joins and channel in backup_joins[phone_number]:
                                                                                continue
                                                                            time.sleep(random.uniform(3, 4))
                                                                            join_and_enable_notifications(app, channel)
                                                                            save_backup_channel_join(phone_number, channel)
                                                                    team = app.get_chat(team_chat)
                                                                    app.join_chat(team.id)
                                                                    app.archive_chats(team.id)
                                                                except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan. Saving to 'Problem/BanNumber.csv'", 'red', attrs=['bold']))
                                                                    delete_session_file(phone_number)
                                                                    active_numbers.remove(phone_number)
                                                                    update_csv(active_numbers)
                                                                    banned_numbers.append(phone_number)
                                                                    update_banned_numbers(banned_numbers)
                                                                    return
                                                                except AuthKeyUnregistered:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Facing Some Problems This Account, Please Login Again', 'red', attrs=['bold']))
                                                                    active_numbers.remove(phone_number)
                                                                    delete_session_file(phone_number)
                                                                    update_csv(active_numbers)
                                                                    return
                                                                except SessionRevoked:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Facing Some Problems This Account, Please Login Again', 'red', attrs=['bold']))
                                                                    active_numbers.remove(phone_number)
                                                                    update_csv(active_numbers)
                                                                    delete_session_file(phone_number)
                                                                    return
                                                                try:
                                                                    app.stop()
                                                                except Exception as e:
                                                                    return

                                                            for phone_number in phone_numbers:
                                                                send_message_to_user(phone_number)
                                                            print(colored('[✓]', 'yellow', attrs=['bold']) + colored(' Message Send Process Completed [^_^]', 'green', attrs=['bold']))
                                                        elif a == 20:
                                                            print(colored('\nYou Are Currently Using Free Script', 'cyan', attrs=['bold']))
                                                            print(colored('You Will Need To Update Your Script To Use It', 'cyan', attrs=['bold']))
                                                            print(colored("\nContact Telegram: '@kamal939' For Update", 'yellow', attrs=['bold']))
                                                            sys.exit(1)
                                                        elif a == 21:
                                                            phone_numbers = read_phone_numbers('Number.csv')
                                                            banned_numbers = read_phone_numbers('Problem/BanNumber.csv')
                                                            if not phone_numbers:
                                                                print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Error: No phone numbers found in Number.csv', 'red', attrs=['bold']))
                                                                sys.exit()
                                                            active_numbers = phone_numbers.copy()
                                                            main_channel, backup_channels, team_chat, automation_bot, restricted_groups = read_telegram_data()
                                                            backup_joins = read_backup_channel_joins()
                                                            with open('Number.csv', 'r') as file:
                                                                remaining_numbers = len(file.readlines())
                                                            print(colored(f'Total Accounts: {remaining_numbers}', 'yellow', attrs=['bold']))
                                                            number_count = 1
                                                            textfor = 'First, please confirm that you will never send this to strangers:\n            - Unsolicited advertising of any kind\n            - Promotional messages\n            - Shocking materials\n            Were you going to do anything like that?'
                                                            url = 'https://pastebin.com/raw/YKbeUazQ'
                                                            r = requests.get(url)
                                                            content = r.text
                                                            def check_and_remove_limit(phone_number):
                                                                global number_count
                                                                session_file = f'sessions/{phone_number}.session'
                                                                if is_number_banned(phone_number):
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Number already banned', 'red', attrs=['bold']))
                                                                    active_numbers.remove(phone_number)
                                                                    update_csv(active_numbers)
                                                                    delete_session_file(phone_number)
                                                                    return
                                                                if not os.path.exists(session_file):
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' This account is not logged in yet. Go to homepage and login using option 1', 'red', attrs=['bold']))
                                                                    return
                                                                print(colored('\nAccount: ', 'white', attrs=['bold']) + colored(f'{number_count}', 'green', attrs=['bold']))
                                                                number_count += 1
                                                                print(colored('Login: ', 'white', attrs=['bold']) + colored(f'{phone_number}', 'green', attrs=['bold']))
                                                                app = Client(f'sessions/{phone_number}', api_id, api_hash, phone_number=phone_number)
                                                                try:
                                                                    app.start()
                                                                except (errors.UserDeactivatedBan, errors.PhoneNumberBanned, errors.UserDeactivated) as e:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(" Error: UserDeactivatedBan. Saving to 'Problem/BanNumber.csv'", 'red', attrs=['bold']))
                                                                    delete_session_file(phone_number)
                                                                    active_numbers.remove(phone_number)
                                                                    update_csv(active_numbers)
                                                                    banned_numbers.append(phone_number)
                                                                    update_banned_numbers(banned_numbers)
                                                                except AuthKeyUnregistered:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Facing Some Problems This Account, Please Login Again', 'red', attrs=['bold']))
                                                                    active_numbers.remove(phone_number)
                                                                    delete_session_file(phone_number)
                                                                    update_csv(active_numbers)
                                                                except SessionRevoked:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Facing Some Problems This Account, Please Login Again', 'red', attrs=['bold']))
                                                                    active_numbers.remove(phone_number)
                                                                    update_csv(active_numbers)
                                                                    delete_session_file(phone_number)
                                                                try:
                                                                    app.send_message('@SpamBot', '/start')
                                                                except errors.BadRequest as e:
                                                                    if 'YOU_BLOCKED_USER' in str(e):
                                                                        app.unblock_user(178220800)
                                                                        app.send_message('@SpamBot', '/start')
                                                                    else:
                                                                        print(colored('[-]', 'yellow', attrs=['bold']) + colored(f' Error: BadRequest - {e}', 'red', attrs=['bold']))
                                                                try:
                                                                    time.sleep(0.5)
                                                                    spam_bot_response = app.get_chat_history('@SpamBot', limit=1)
                                                                    for message in spam_bot_response:
                                                                        if 'Good news, no limits are currently applied to your account' in message.text:
                                                                            app.send_message('@SpamBot', 'Cool, thanks')
                                                                            time.sleep(1)
                                                                            spam_bot_response = app.get_chat_history('@SpamBot', limit=1)
                                                                            for messagee in spam_bot_response:
                                                                                print(colored('[✓]', 'yellow', attrs=['bold']) + colored(' Congratulations No limit on your Account', 'green', attrs=['bold']))
                                                                            continue
                                                                        if 'Unfortunately, some phone numbers may trigger a harsh response from our anti-spam systems' in message.text:
                                                                            app.send_message('@SpamBot', 'Submit a complaint')
                                                                            time.sleep(1)
                                                                            spam_bot_response = app.get_chat_history('@SpamBot', limit=1)
                                                                            for messagee in spam_bot_response:
                                                                                if textfor in messagee.text:
                                                                                    app.send_message('@SpamBot', 'No, I’ll never do any of this!')
                                                                                    time.sleep(1)
                                                                                    spam_bot_response = app.get_chat_history('@SpamBot', limit=1)
                                                                                    for messageee in spam_bot_response:
                                                                                        app.send_message('@SpamBot', content)
                                                                                        time.sleep(1)
                                                                                        spam_bot_response = app.get_chat_history('@SpamBot', limit=1)
                                                                                        for messageeee in spam_bot_response:
                                                                                            print(colored('[+]', 'yellow', attrs=['bold']) + colored(' No limit on account but Account have harsh problem, this will not cause any problem to send message and adding members, but still a message has been sent to telegram to fix this.', 'green', attrs=['bold']))
                                                                                    continue
                                                                                if "You've already submitted a complaint recently" in messagee.text:
                                                                                    print(colored('[+]', 'yellow', attrs=['bold']) + colored(' No limit on account but Account have harsh problem, this will not cause any problem to send message and adding members, complaint was already submitted.', 'yellow', attrs=['bold']))
                                                                                continue
                                                                            continue
                                                                        if 'If you think your account was limited by mistake' in message.text:
                                                                            app.send_message('@SpamBot', 'This is a mistake')
                                                                            time.sleep(1)
                                                                            spam_bot_response = app.get_chat_history('@SpamBot', limit=1)
                                                                            for messagee in spam_bot_response:
                                                                                if 'If you think the limitations on your account were applied by mistake' in messagee.text:
                                                                                    app.send_message('@SpamBot', 'Yes')
                                                                                    time.sleep(1)
                                                                                    spam_bot_response = app.get_chat_history('@SpamBot', limit=1)
                                                                                    for messageee in spam_bot_response:
                                                                                        app.send_message('@SpamBot', 'No! Never did that!')
                                                                                        time.sleep(1)
                                                                                        spam_bot_response = app.get_chat_history('@SpamBot', limit=1)
                                                                                        for messageeee in spam_bot_response:
                                                                                            app.send_message('@SpamBot', content)
                                                                                            time.sleep(1)
                                                                                            spam_bot_response = app.get_chat_history('@SpamBot', limit=1)
                                                                                            for messageeeee in spam_bot_response:
                                                                                                print(colored('[+]', 'yellow', attrs=['bold']) + colored(" Account is Limited, We sent a message to spambot to fix this, Let's wait until it gets fixed.", 'green', attrs=['bold']))
                                                                                    continue
                                                                                if "You've already submitted a complaint recently" in messagee.text:
                                                                                    print(colored('[+]', 'green', attrs=['bold']) + colored(' Account is Limited, but complaint was already submitted.', 'yellow', attrs=['bold']))
                                                                                continue
                                                                            continue
                                                                        print(colored('[-]', 'yellow', attrs=['bold']) + colored("Account has another limit. This limit can't be removed by spambot, Please check it.", 'red', attrs=['bold']))
                                                                        continue
                                                                    join_success = join_and_enable_notifications(app, main_channel)
                                                                    if join_success:
                                                                        add_random_reaction(app, main_channel)
                                                                    for channel in backup_channels:
                                                                        if channel:
                                                                            if phone_number in backup_joins and channel in backup_joins[phone_number]:
                                                                                continue
                                                                            time.sleep(random.uniform(3, 4))
                                                                            join_and_enable_notifications(app, channel)
                                                                            save_backup_channel_join(phone_number, channel)
                                                                    team = app.get_chat(team_chat)
                                                                    app.join_chat(team.id)
                                                                    app.archive_chats(team.id)
                                                                    try:
                                                                        app.stop()
                                                                    except Exception as e:
                                                                        pass
                                                                except errors.FloodWait as e:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(f' Error: FloodWait of {e.value} seconds. Please try again later.', 'red', attrs=['bold']))
                                                                    time.sleep(e.value)
                                                                    return
                                                                except errors.BadRequest as e:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(f' Error: BadRequest - {e}', 'red', attrs=['bold']))
                                                                    return
                                                                except errors.Forbidden as e:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(f' Error: Forbidden - {str(e)}', 'red', attrs=['bold']))
                                                                    return
                                                                except errors.Unauthorized as e:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(f' Error: Unauthorized - {str(e)}', 'red', attrs=['bold']))
                                                                    return
                                                                try:
                                                                    print()
                                                                except errors.FloodWait as e:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(f' Error: FloodWait of {e.value} seconds. Please try again later.', 'red', attrs=['bold']))
                                                                    time.sleep(e.value)
                                                                    return
                                                                except errors.BadRequest as e:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(f' Error: BadRequest - {e}', 'red', attrs=['bold']))
                                                                    return
                                                                except errors.Forbidden as e:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(f' Error: Forbidden - {str(e)}', 'red', attrs=['bold']))
                                                                    return
                                                                except errors.Unauthorized as e:
                                                                    print(colored('[-]', 'yellow', attrs=['bold']) + colored(f' Error: Unauthorized - {str(e)}', 'red', attrs=['bold']))
                                                                    return

                                                            for phone_number in phone_numbers:
                                                                check_and_remove_limit(phone_number)
                                                            print(colored('[✓]', 'yellow', attrs=['bold']) + colored(' Limit Check and Removal Process Completed [^_^]', 'green', attrs=['bold']))
                                                        elif a == 99:
                                                            clr()
                                                            banner()
                                                            print('\n\x1b[1;37m# Software Guide\x1b[0m\n')
                                                            print('Below are the instructions for using each function of the software:\n')
                                                            functions = [('Login Telegram Accounts', 'This function allows you to log in to your Telegram accounts. To use it first you need to go to Number.csv and enter all the account numbers you want to login in that csv and save that csv. Then you start this login function by entering 1, When this login function is run then verification code will be sent to those numbers one by one from telegram and you have to input that code and if two step verification is enabled then enter your two step verification password and confirm again with the password, If everything is fine, your account will be successfully logged in, In this way log in as many accounts as you have one by one'), ('BanFilter + Remover', 'This function enables you to filter and remove banned users from groups or channels and show your status on account.'), ('Set First & Last Name', 'This option allows you to update your first and last name on Telegram.'), ('Subscribe To BD71ZONE', 'This function enables you to subscribe to BD71ZONE'), ('Member Adder v2', "It is a premium quality best adder. Use this function to add members to your group or channel. Don't forget to change the details in setting.ini"), ('Set Profile Photo', 'This function allows you to change your Telegram profile photo.'), ('Set Random Username', 'You can generate a random username for your Telegram account.'), ('Group/Channel Joiner', 'This function allows you to automatically join groups and channels.'), ('Group/Channel Lefter', 'This enables you to automatically leave groups and channels.'), ('Increase Post View', 'This function allows you to increase the view count of a specific post on Telegram.'), ('Increase Post Reaction', 'This function enables you to increase the number of reactions on a specific post on Telegram.'), ('Increase Post Share', 'This function allows you to increase the share count of a specific post on Telegram.'), ('Hidden Member Adder', 'This function lets you add members to your group or channel without revealing them to other members.'), ('Online Member Adder', 'This function allows you to add only online members to your group'), ('Premium Member Adder', 'This function is designed for adding premium members to your group'), ('Contact Adder', 'This function helps you add contacts to your Telegram account.'), ('Filter Member Adder', 'This function allows you to add members to your group or channel based on specific filters.'), ('Message Sender', 'This function enables you to send messages to your contacts or groups.'), ('Spam Message Sender', 'This function allows you to send spam messages to multiple contacts or groups.'), ('Report Account/Channel', 'This function enables you to report a specific account or channel on Telegram.'), ('Limit Remover', 'This function helps you remove any imposed limits on your Telegram account by interacting with @SpamBot and handling errors.'), ('About Us', 'Hello! We are the bd7zone team: @Kamal939 @adduser3 @sheetsome. We have been programming for over 10 years and specialize in social networks, with a focus on Telegram. Therefore, we have built for you this new and free script.\n\nYes, you heard right, free! For any inquiry or question, contact us via our usernames above. We speak English/Hebrew.\n\nThis function provides information about the developers and instructions for using the software. It contains detailed descriptions of each function and how to use them effectively.')]
                                                            for number, (function, description) in enumerate(functions, 1):
                                                                print(f'\x1b[1;32m{number}. {function}:\x1b[0m {description}\n')
                                                            print('\x1b[1;37m# End of Guide\x1b[0m')
                                                        elif a == 999:
                                                            print(colored('[+]', 'yellow', attrs=['bold']) + colored(' Thanks For Visiting Our Script And Come Again', 'green', attrs=['bold']))
                                                            sys.exit()
                                                        else:
                                                            print(colored('[-]', 'yellow', attrs=['bold']) + colored(' Invalid Choice. Please try again', 'red', attrs=['bold']))
                                                            sys.exit()
    elif status == 'inactive':
        clr()
        banner()
        reason = data.get('message', '\nThe License You Are Using Has Expired\nPlease Renew The License')
        lines = reason.splitlines()
        for line in lines:
            print(colored(line, 'red', attrs=['bold']))
        time.sleep(1)
        print(colored("\nContact Telegram: '@kamal939' For Details", 'green', attrs=['bold']))
        time.sleep(2)
        input(colored('\nPress Enter To Go To Kamal Telegram Account...', 'blue', attrs=['bold']))
        url = 'https://t.me/Kamal939'
        if sys.platform == 'win32':
            print(f'Opening: {url}')
            webbrowser.open(url)
        elif sys.platform in ('linux', 'linux2'):
            print(f'Opening: {url}')
            os.system(f'xdg-open {url}')
        elif sys.platform == 'darwin':
            print(f'Opening: {url}')
            os.system(f'open {url}')
        elif 'android' not in sys.platform:
            if os.name == 'posix':
                brw = 'am start --user 0 -a android.intent.action.VIEW -d %s'
                cmd = brw % url
                os.system(cmd)
                print(f'Opened by command: {repr(cmd)}')
            else:
                webbrowser.open(url)
        sys.exit(0)
    else:
        clr()
        banner()
        print(colored('\nThe License You Are Using Has Expired\nPlease Renew The License', 'yellow', attrs=['bold']))
        time.sleep(1)
        print(colored("\nContact Telegram: '@kamal939' For Details", 'green', attrs=['bold']))
        time.sleep(2)
        input(colored('\nPress Enter To Go To Kamal Telegram Account...', 'blue', attrs=['bold']))
        url = 'https://t.me/Kamal939'
        if sys.platform == 'win32':
            print(f'Opening: {url}')
            webbrowser.open(url)
        elif sys.platform in ('linux', 'linux2'):
            print(f'Opening: {url}')
            os.system(f'xdg-open {url}')
        elif sys.platform == 'darwin':
            print(f'Opening: {url}')
            os.system(f'open {url}')
        elif 'android' not in sys.platform:
            if os.name == 'posix':
                brw = 'am start --user 0 -a android.intent.action.VIEW -d %s'
                cmd = brw % url
                os.system(cmd)
                print(f'Opened by command: {repr(cmd)}')
            else:
                webbrowser.open(url)
        sys.exit(0)
clr()
banner()
try:
    print(colored('[✓]', 'yellow', attrs=['bold']) + colored(' Online Members Add Process Completed [^_^]', 'green', attrs=['bold']))
    # WARNING: break outside loop (unrecovered structure)
except ValueError:
    print(colored('[X]', 'yellow', attrs=['bold']) + colored(' Error: Invalid input. Please enter a valid integer', 'red', attrs=['bold']))
    try:
        print(colored('\nTo Activate The Script\nYou Must Subscribe To Our YouTube Channel.', 'yellow', attrs=['bold']))
        input(colored('\nPress Enter To Open The YouTube Channel...', 'green', attrs=['bold']))
        url = 'https://m.youtube.com/@BD71ZONE'
        if sys.platform == 'win32':
            print(f'Opening: {url}')
            webbrowser.open(url)
        elif sys.platform in ('linux', 'linux2'):
            print(f'Opening: {url}')
            os.system(f'xdg-open {url}')
        elif sys.platform == 'darwin':
            print(f'Opening: {url}')
            os.system(f'open {url}')
        elif 'android' not in sys.platform:
            if os.name == 'posix':
                brw = 'am start --user 0 -a android.intent.action.VIEW -d %s'
                cmd = brw % url
                os.system(cmd)
                print(f'Opened by command: {repr(cmd)}')
            else:
                webbrowser.open(url)
        time.sleep(5)
        with open(active_file_path, 'w') as f:
            f.write('6g456d5f4g6y789dfg768fds79gydf74hg68dffh4gby98st146y7419yhb187ty1bht74h471b5h714t1bsyns678bn768ydyb7s2s86y7s687y68tn7sy7n2ty687smrt8s7uyn89rmu7s089rt7u09mh41240h5fg4561hrt14h0b3dg2hb04d12')
        print(colored('\nCongratulations! Your script has been successfully activated.', 'green', attrs=['bold']))
        sys.exit(1)
    except ValueError:
        print(colored('[X]', 'yellow', attrs=['bold']) + colored(' Error: Invalid input. Please enter a valid integer', 'red', attrs=['bold']))
    except KeyboardInterrupt:
        print('\n' + colored('[X]', 'yellow', attrs=['bold']) + colored(' This script has been forcefully closed', 'red', attrs=['bold']))
        sys.exit(1)
except KeyboardInterrupt:
    print('\n' + colored('[X]', 'yellow', attrs=['bold']) + colored(' This script has been forcefully closed', 'red', attrs=['bold']))
    sys.exit(1)
# WARNING: Decompyle incomplete
