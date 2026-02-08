# 🔐 Flask Login App

Schöne Login-Webseite mit Benutzerverwaltung und modernem Design.

## 🚀 Schnellstart

### Lokal starten (nur im Heimnetz)
```bash
cd login-app
pip install -r requirements.txt
python3 app.py
```

Dann öffnen: http://localhost:5000

### Kostenlos von überall erreichen (Internet)

#### Option 1: Cloudflare Tunnel (EMPFOHLEN - 100% kostenlos)
```bash
python3 host.py --cloudflare
```
- Kein Account nötig
- Subdomain: https://deine-app.trycloudflare.com
- Funktioniert von Handy & PC

#### Option 2: ngrok
```bash
python3 host.py --ngrok
```
- Requires signup bei ngrok.com
- Kostenlose Version verfügbar

#### Option 3: Nur im WLAN
```bash
python3 host.py
```
- Nur erreichbar im gleichen Netzwerk
- Handy muss im selben WiFi sein

## 📱 Zugang vom Handy

1. Verbinde Handy mit demselben WiFi wie der PC
2. Finde deine IP-Adresse:
   ```bash
   hostname -I
   ```
3. Öffne: http://192.168.x.x:5000

## ✨ Features

- 🔐 Registrierung & Login
- 👤 Benutzer-Dashboard
- 💾 SQLite Datenbank
- 📱 Responsive Design (funktioniert auf Handy)
- 🎨 Modernes UI mit Animationen
- 🔒 Sichere Passwort-Hashing

## 📁 Dateien

```
login-app/
├── app.py           # Flask Application
├── host.py          # Hosting Script
├── requirements.txt # Dependencies
└── README.md        # Diese Datei
```

## 🔧 Technologien

- **Backend:** Flask (Python)
- **Database:** SQLite
- **Frontend:** HTML + CSS (modern, responsive)
- **Styling:** Custom CSS (kein Bootstrap nötig)

## 🛠️ Entwicklung

```bash
# Code ändern
nano app.py

# Neustart
python3 host.py
```

## 📊 Screenshots

Die App hat:
- Sauberes, modernes Design
- Glüender Gradient-Hintergrund
- Responsive Layout (funktioniert auf allen Geräten)
- Schnelle Ladezeiten
- Benutzerfreundliche Fehlermeldungen

## 🌐 Hosting-Optionen im Vergleich

| Option | Kosten | Account | Subdomain | Speed |
|--------|--------|---------|-----------|-------|
| Cloudflare | Kostenlos | Nein | trycloudflare.com | Schnell |
| ngrok | Kostenlos | Ja | Random | Mittel |
| Lokal IP | Kostenlos | Nein | Keine | Schnellstes |

## 📝 Lizenz

MIT
