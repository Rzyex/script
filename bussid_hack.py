# module

import os, sys, time
import datetime
import requests
from colorama import Fore, init

# WARNA TULISAN

Fore = Fore
red = Fore.LIGHTRED_EX
green = Fore.LIGHTGREEN_EX
yellow = Fore.LIGHTYELLOW_EX
blue = Fore.LIGHTBLUE_EX
white = Fore.WHITE

# bersihin dulu
os.system("cls||clear")


def tampilannyacok():
    print(f"{yellow}============================================================")
    print(f"{green}              SCRIPT NYA COPO BANGET COK HAYUKKK")
    print(f"{yellow}============================================================")
    print("")
    print(f"{white}1. {green}NUYUL/TOPUP UANG BUSSID SENDIRI")
    print(f"{white}2. {red}KELUAR/EXIT")

    ngentot = input(f"{yellow}PILIH TUH SALAH SATU APA AJA: ")
    if ngentot == "1":
        print("")
    elif ngentot == "2":
        sys.exit()


tampilannyacok()

kontollodon = input(f"{blue}MASUKKAN TOKEN BUSSID UNTUK TOPUP : ")

record = [
    {'Key': {'sourceCity': 'MLG', 'destinationCity': 'SBY', ...}},
    {'Key': {'sourceCity': 'SBY', 'destinationCity': 'SMG', ...}},
    {'Key': {'sourceCity': 'SBY', 'destinationCity': 'CBN', ...}},
    {'Key': {'sourceCity': 'SMG', 'destinationCity': 'CBN', ...}},
    {'Key': {'sourceCity': 'SBY', 'destinationCity': 'CBN', ...}},
    {'Key': {'sourceCity': 'SBY', 'destinationCity': 'JKT', ...}},
    {'Key': {'sourceCity': 'CBN', 'destinationCity': 'JKT', ...}},
    {'Key': {'sourceCity': 'MLG', 'destinationCity': 'JKT', ...}},
    {'Key': {'sourceCity': 'SBY', 'destinationCity': 'JKT', ...}},
    {'Key': {'sourceCity': 'JKT', 'destinationCity': 'P_Merak', ...}}
]

counter = 0
