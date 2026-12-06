#!/usr/bin/env python3
"""
Cyber Pemula Toolkit — Praktik Audit & Defensif.
"""
import os
import sys
import socket
import requests
import dns.resolver
import time

R = "\033[0m"
B = "\033[1m"
G = "\033[32m"
Y = "\033[33m"
C = "\033[36m"
RD = "\033[31m"

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def pause():
    input(f"\n{Y}Tekan Enter untuk kembali...{R}")

def print_header():
    clear()
    print(f"""{C}
  ____      _               _   _             
 / ___|   _| |__   ___ _ __| | | |_   _ _ __  
| |  | | | | '_ \ / _ \ '__| |_| | | | | '_ \ 
| |__| |_| | |_) |  __/ |  |  _  | |_| | |_) |
 \____\__, |_.__/ \___|_|  |_| |_|\__,_| .__/ 
      |___/                           |_|    
{R}""")
    print(f"      {Y}[ CYBERSECURITY BEGINNER TOOLKIT ]{R}\n")

# ─── 1. SUBDOMAIN FINDER ───────────────────────────────────────
def subdomain_finder():
    print_header()
    print(f"{B}=== 1. SUBDOMAIN FINDER ==={R}")
    print("Mencari subdomain publik dari sebuah domain.\n")
    
    domain = input("Masukkan domain (contoh: google.com): ").strip()
    if not domain: return

    # Daftar kata umum untuk ditebak
    wordlist = ["www", "mail", "api", "dev", "admin", "blog", "shop", "support", "test", "portal"]
    
    print(f"\n[*] Memindai subdomain umum pada {domain}...")
    for sub in wordlist:
        target = f"{sub}.{domain}"
        try:
            ip = socket.gethostbyname(target)
            print(f"  {G}[FOUND] {target} -> {ip}{R}")
        except socket.gaierror:
            pass # Tidak ada IP, berarti subdomain tidak ada
    pause()

# ─── 2. DNS RECORD CHECKER ─────────────────────────────────────
def dns_checker():
    print_header()
    print(f"{B}=== 2. DNS RECORD CHECKER ==={R}")
    print("Melihat informasi DNS (A, MX, TXT, NS) dari domain.\n")
    
    domain = input("Masukkan domain (contoh: google.com): ").strip()
    if not domain: return

    records = ["A", "MX", "TXT", "NS"]
    for rec in records:
        try:
            answers = dns.resolver.resolve(domain, rec)
            print(f"\n{G}[+] Record {rec}:{R}")
            for rdata in answers:
                print(f"    - {rdata.to_text()}")
        except dns.resolver.NoAnswer:
            print(f"\n{Y}[-] Record {rec}: Tidak ada.{R}")
        except Exception as e:
            print(f"\n{RD}[!] Error {rec}: {e}{R}")
    pause()

# ─── 3. SECURITY HEADERS ANALYZER ──────────────────────────────
def header_analyzer():
    print_header()
    print(f"{B}=== 3. SECURITY HEADER ANALYZER ==={R}")
    print("Mengecek apakah website punya proteksi dasar (Defensif).\n")
    
    url = input("Masukkan URL (contoh: https://google.com): ").strip()
    if not url.startswith("http"): url = "https://" + url

    try:
        r = requests.get(url, timeout=5)
        headers = r.headers
        
        checks = {
            "Strict-Transport-Security": "Mencegah HTTP Downgrade",
            "Content-Security-Policy": "Mencegah XSS",
            "X-Frame-Options": "Mencegah Clickjacking",
            "X-Content-Type-Options": "Mencegah MIME Sniffing"
        }
        
        print(f"\n[*] Hasil Analisis Header untuk {url}:")
        for h, desc in checks.items():
            if h in headers:
                print(f"  {G}[AMAN] {h} (ADA){R}")
            else:
                print(f"  {RD}[BOCOR] {h} (TIDAK ADA) - {desc}{R}")
                
        # Info tambahan
        print(f"\n{C}Info Tambahan:{R}")
        print(f"  Server: {headers.get('Server', 'Hidden')}")
        print(f"  X-Powered-By: {headers.get('X-Powered-By', 'Hidden')}")
    except Exception as e:
        print(f"{RD}[!] Gagal konek: {e}{R}")
    pause()

# ─── 4. PORT SCANNER (LOCALHOST) ───────────────────────────────
def port_scanner():
    print_header()
    print(f"{B}=== 4. PORT SCANNER (LOCALHOST) ==={R}")
    print("Memindai port terbuka di HP/kamu sendiri (Legal).\n")
    
    target = "127.0.0.1" # Hanya bisa scan diri sendiri
    ports = [21, 22, 80, 443, 8080, 3306]
    
    print(f"[*] Memindai port di {target}...")
    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        result = s.connect_ex((target, port))
        if result == 0:
            print(f"  {G}[OPEN] Port {port}{R}")
        s.close()
        
    print(f"\n{Y}Catatan: Tidak ada port yang terbuka dari daftar berarti HP-mu aman.{R}")
    pause()

# ─── 5. IP GEOLOCATION ─────────────────────────────────────────
def ip_geo():
    print_header()
    print(f"{B}=== 5. IP GEOLOCATION ==={R}")
    print("Melihat lokasi server dari domain/IP.\n")
    
    target = input("Masukkan domain/IP (contoh: facebook.com): ").strip()
    if not target: return

    try:
        ip = socket.gethostbyname(target)
        print(f"[+] IP Address: {ip}")
        
        # Pakai API gratis ip-api.com
        r = requests.get(f"http://ip-api.com/json/{ip}", timeout=5).json()
        if r.get("status") == "success":
            print(f"\n{G}=== Lokasi Server ==={R}")
            print(f"  Negara : {r.get('country')}")
            print(f"  Kota   : {r.get('city')}")
            print(f"  ISP    : {r.get('isp')}")
            print(f"  Lat/Lon: {r.get('lat')}, {r.get('lon')}")
        else:
            print(f"{RD}[!] Gagal mendapatkan data lokasi.{R}")
    except Exception as e:
        print(f"{RD}[!] Error: {e}{R}")
    pause()

# ─── MAIN MENU ─────────────────────────────────────────────────
def menu():
    while True:
        print_header()
        print(f"  {B}[1]{R} Subdomain Finder (Cari subdomain)")
        print(f"  {B}[2]{R} DNS Record Checker (Cek DNS)")
        print(f"  {B}[3]{R} Security Header Analyzer (Cek proteksi web)")
        print(f"  {B}[4]{R} Port Scanner Localhost (Cek port HP sendiri)")
        print(f"  {B}[5]{R} IP Geolocation (Cek lokasi server)")
        print(f"  {B}[0]{R} Keluar")
        
        ch = input(f"\n{Y}Pilih menu: {R}").strip()
        
        if ch == "1": subdomain_finder()
        elif ch == "2": dns_checker()
        elif ch == "3": header_analyzer()
        elif ch == "4": port_scanner()
        elif ch == "5": ip_geo()
        elif ch == "0": 
            print(f"\n{G}Tetap jadi White Hat!{R}")
            sys.exit(0)
        else:
            print(f"{RD}Pilihan tidak valid.{R}")
            time.sleep(1)

if __name__ == "__main__":
    try:
        menu()
    except KeyboardInterrupt:
        print(f"\n{RD}Keluar.{R}")
        sys.exit(0)
