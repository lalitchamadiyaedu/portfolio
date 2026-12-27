"""Start the portfolio with Python 3.12 or 3.13."""
import os
import pathlib
import secrets
import subprocess
import sys
import venv
from getpass import getpass
from urllib.parse import urlsplit

base=pathlib.Path(__file__).resolve().parent
os.chdir(base)
if sys.version_info<(3,12):
    raise SystemExit("Use Python 3.12 or 3.13.")
python=base/'.venv'/('Scripts/python.exe' if os.name=='nt' else 'bin/python')
if not python.exists():
    venv.create(base/'.venv',with_pip=True)
def run(*args):
    subprocess.run([str(python),*args],check=True)

run('-m','pip','install','-r','requirements.txt','--disable-pip-version-check')
if os.getenv('DATABASE_URL') or os.getenv('DEBUG'):
    raise SystemExit('Run the launcher in a clean terminal without DATABASE_URL or DEBUG already set.')
config=base/'.env'
if not config.exists():
    print("1. Connect to your prepared Neon database (lalit_portfolio)")
    print("2. Try a separate offline copy using SQLite")
    answer=input("Select 1 or 2: ").strip()
    if answer not in ('1','2'):
        raise SystemExit('No changes made. Restart and choose 1 or 2.')
    settings='DEBUG=1\nSECRET_KEY='+secrets.token_urlsafe(64)+'\nALLOWED_HOSTS=localhost,127.0.0.1\n'
    if answer=='1':
        value=getpass("Paste the Neon URI only (hidden): ").strip()
        uri=urlsplit(value)
        if (uri.scheme not in ['postgres','postgresql'] or uri.path!='/lalit_portfolio'
            or not (uri.hostname or '').endswith('.neon.tech') or not uri.password
            or any(c in value for c in ("'",'"',"\n","\r"," ","#","$"))):
            raise SystemExit("Expected the Neon Connect URI for lalit_portfolio. No settings saved.")
        if 'sslmode=' not in value:
            value+=('&' if '?' in value else '?')+'sslmode=require'
        settings+="DATABASE_URL='"+value+"'\n"
    with os.fdopen(os.open(config,os.O_WRONLY | os.O_CREAT | os.O_EXCL,0o600),'w') as handle:
        handle.write(settings)
run('manage.py','migrate')
run('manage.py','collectstatic','--noinput')
run('manage.py','shell','-c',"""from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.conf import settings
if not settings.DEBUG:
    raise SystemExit("The local launcher requires a development .env")
if not get_user_model().objects.filter(is_superuser=True).exists():
    print("Choose your admin username and password. Password keystrokes are hidden.")
    call_command("createsuperuser")""")
print("Portfolio   http://127.0.0.1:8000/\nAdmin       http://127.0.0.1:8000/admin/",flush=True)
run('manage.py','runserver','127.0.0.1:8000','--noreload')
