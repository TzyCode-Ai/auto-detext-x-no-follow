import os
from dotenv import load_dotenv
from twitter.scraper import Scraper
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import track
import csv
from datetime import datetime

# Inisialisasi console buat tampilan kece
console = Console()

# Muat variabel dari .env
load_dotenv()
CT0 = os.getenv("CT0")
AUTH_TOKEN = os.getenv("AUTH_TOKEN")
USERNAME = os.getenv("USERNAME")  # Username target, misalnya 'aimish'

# Print buat debug
print(f"USERNAME dari .env: {USERNAME}")

# Validasi kredensial
if not all([CT0, AUTH_TOKEN, USERNAME]):
    console.print(
        Panel(
            "🚨 [bold red]Error[/]: File .env nggak lengkap, bro! Pastikan ada CT0, AUTH_TOKEN, dan USERNAME.\n"
            "Contoh .env:\nCT0=xxx\nAUTH_TOKEN=xxx\nUSERNAME=aimish\n"
            "Ambil cookies dari browser setelah login ke x.com.",
            title="Kesalahan Konfigurasi",
            border_style="red"
        )
    )
    exit(1)

# Inisialisasi Scraper pake cookies
try:
    cookies = {
        "ct0": CT0,
        "auth_token": AUTH_TOKEN
    }
    scraper = Scraper(cookies=cookies)
    console.print(Panel("✅ [bold green]Berhasil login pake cookies![/]", title="Status Koneksi", border_style="green"))
except Exception as e:
    console.print(Panel(f"🚨 [bold red]Gagal login pake cookies:[/] {e}\nCek cookies-mu atau akun kena batasan!", title="Kesalahan", border_style="red"))
    exit(1)

# Hardcode user_id untuk @aimish
user_id = '1797556349859225600'

# Fungsi buat ambil data following
def get_following(user_id):
    following = []
    console.print("[cyan]Mengambil daftar akun yang kamu follow...[/]")
    try:
        result = scraper.following([user_id], limit=1000)
        for page in track(result, description="Progress"):
            print(f"Debug response page: {page}")  # Debug print
            if not page or 'data' not in page or 'user' not in page['data'] or 'result' not in page['data']['user'] or 'timeline' not in page['data']['user']['result'] or 'timeline' not in page['data']['user']['result']['timeline'] or 'instructions' not in page['data']['user']['result']['timeline']['timeline']:
                console.print(Panel("⚠️ [yellow]Warning:[/] Response kosong atau struktur beda. Mungkin akun private atau batasan.", title="Warning", border_style="yellow"))
                continue
            instructions = page['data']['user']['result']['timeline']['timeline']['instructions']
            if instructions and len(instructions) > 0 and 'entries' in instructions[0]:
                for entry in instructions[0]['entries']:
                    if 'content' in entry and 'itemContent' in entry['content'] and 'user_results' in entry['content']['itemContent'] and 'result' in entry['content']['itemContent']['user_results'] and 'legacy' in entry['content']['itemContent']['user_results']['result']:
                        following.append(entry['content']['itemContent']['user_results']['result']['legacy']['screen_name'])
            else:
                console.print(Panel("⚠️ [yellow]Warning:[/] 'entries' tidak ada di response. Cek cookies atau akun.", title="Warning", border_style="yellow"))
    except Exception as e:
        console.print(Panel(f"🚨 [bold red]Gagal ambil following:[/] {e}\nMungkin akun private, cookies invalid, atau server X blok request.", title="Kesalahan", border_style="red"))
        exit(1)
    return following

# Fungsi buat ambil data followers
def get_followers(user_id):
    followers = []
    console.print("[cyan]Mengambil daftar pengikutmu...[/]")
    try:
        result = scraper.followers([user_id], limit=1000)
        for page in track(result, description="Progress"):
            print(f"Debug response page: {page}")  # Debug print
            if not page or 'data' not in page or 'user' not in page['data'] or 'result' not in page['data']['user'] or 'timeline' not in page['data']['user']['result'] or 'timeline' not in page['data']['user']['result']['timeline'] or 'instructions' not in page['data']['user']['result']['timeline']['timeline']:
                console.print(Panel("⚠️ [yellow]Warning:[/] Response kosong atau struktur beda. Mungkin akun private atau batasan.", title="Warning", border_style="yellow"))
                continue
            instructions = page['data']['user']['result']['timeline']['timeline']['instructions']
            if instructions and len(instructions) > 0 and 'entries' in instructions[0]:
                for entry in instructions[0]['entries']:
                    if 'content' in entry and 'itemContent' in entry['content'] and 'user_results' in entry['content']['itemContent'] and 'result' in entry['content']['itemContent']['user_results'] and 'legacy' in entry['content']['itemContent']['user_results']['result']:
                        followers.append(entry['content']['itemContent']['user_results']['result']['legacy']['screen_name'])
            else:
                console.print(Panel("⚠️ [yellow]Warning:[/] 'entries' tidak ada di response. Cek cookies atau akun.", title="Warning", border_style="yellow"))
    except Exception as e:
        console.print(Panel(f"🚨 [bold red]Gagal ambil followers:[/] {e}\nMungkin akun private, cookies invalid, atau server X blok request.", title="Kesalahan", border_style="red"))
        exit(1)
    return followers

# Fungsi buat simpan hasil ke CSV
def save_to_csv(non_followback):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"non_followback_{timestamp}.csv"
    with open(filename, 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['Username'])
        for user in non_followback:
            writer.writerow([f"@{user}"])
    console.print(Panel(f"📁 [bold green]Hasil disimpan ke {filename}, cek folder bro![/]", title="Sukses", border_style="green"))

# Main program
try:
    console.print(Panel(f"🔍 [bold cyan]Memeriksa akun yang tidak follow back untuk @aimish...[/]", title="Selamat Datang", border_style="cyan"))
    following = get_following(user_id)
    followers = get_followers(user_id)
    non_followback = [user for user in following if user not in followers]

    console.print(Panel(
        f"📊 [bold]Statistik Akun[/]\n"
        f"Total Following: {len(following)}\n"
        f"Total Followers: {len(followers)}\n"
        f"Akun yang tidak follow back: {len(non_followback)}",
        title="Ringkasan", border_style="blue"
    ))

    if non_followback:
        table = Table(title="Akun yang Tidak Follow Back", show_header=True, header_style="bold magenta", border_style="bright_yellow")
        table.add_column("No", style="cyan", justify="center")
        table.add_column("Username", style="green")
        for idx, user in enumerate(non_followback, 1):
            table.add_row(str(idx), f"@{user}")
        console.print(table)
        save_to_csv(non_followback)
    else:
        console.print(Panel("🎉 [bold green]Selamat! Semua akun yang kamu follow sudah follow back![/]", title="Hasil", border_style="green"))

except Exception as e:
    console.print(Panel(
        f"🚨 [bold red]Terjadi kesalahan:[/] {e}\n"
        "💡 Pastikan:\n"
        "- Cookies di .env bener (ct0 dan auth_token).\n"
        "- Akunmu nggak dikunci, private, atau kena ban.\n"
        "- Kalau masih error, coba update library atau pakai tweepy dengan API resmi (butuh Basic tier).\n"
        "Cek [link=https://github.com/trevorhobenshield/twitter-api-client]repo GitHub[/link] buat detail.",
        title="Kesalahan", border_style="red"
    ))