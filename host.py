#!/usr/bin/env python3
"""
🚀 Login App Host Script
========================
Start the Flask app and optionally expose it to the internet.

Usage:
    python3 host.py                    # Local only
    python3 host.py --cloudflare      # With Cloudflare Tunnel (free!)
    python3 host.py --ngrok           # With ngrok (requires auth token)
    python3 host.py --help            # Show help
"""

import os, sys, subprocess, time, signal
from pathlib import Path

# Install cloudflared if not present
def install_cloudflared():
    """Download and install cloudflared."""
    url = "https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-arm64"
    if os.uname().machine not in ['aarch64', 'arm64']:
        url = "https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64"
    
    print("⬇️  Installing cloudflared...")
    subprocess.run(["curl", "-L", "-o", "/tmp/cloudflared", url], check=True)
    os.chmod("/tmp/cloudflared", 0o755)
    print("✅ cloudflared installed!")

def start_flask():
    """Start the Flask application."""
    print("\n" + "="*60)
    print("🚀 Starting Flask Login App...")
    print("="*60)
    
    # Install requirements if needed
    subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], check=True)
    
    print("\n📍 Deine Login-App:")
    print("   Local:      http://localhost:5000")
    print("   Im Netzwerk: http://192.168.x.x:5000")
    print("\n" + "="*60 + "\n")
    
    # Start Flask
    proc = subprocess.Popen([sys.executable, "app.py"], cwd=Path(__file__).parent)
    return proc

def start_cloudflare_tunnel():
    """Start Cloudflare Tunnel for free internet access."""
    cloudflared = "/tmp/cloudflared"
    
    if not os.path.exists(cloudflared):
        install_cloudflared()
    
    print("\n" + "="*60)
    print("🌐 Starting Cloudflare Tunnel...")
    print("="*60)
    print("\n⏳ Creating tunnel (might take a few seconds)...")
    print("📡 Your app will be available at:")
    print("   https://your-app.trycloudflare.com\n")
    
    proc = subprocess.Popen([
        cloudflared, "tunnel", "--url", "http://localhost:5000"
    ], cwd=Path(__file__).parent)
    
    return proc

def start_ngrok():
    """Start ngrok tunnel."""
    print("\n" + "="*60)
    print("🌐 Starting ngrok...")
    print("="*60)
    
    # Check if ngrok is installed
    ngrok_path = subprocess.run(["which", "ngrok"], capture_output=True).stdout.decode().strip()
    
    if not ngrok_path:
        print("\n⬇️  Installing ngrok...")
        subprocess.run(["snap", "install", "ngrok"], check=False) or \
        subprocess.run(["brew", "install", "ngrok"], check=False) or \
        print("⚠️  Please install ngrok manually: https://ngrok.com/download")
        return None
    
    print("\n📡 Your app will be available at:")
    print("   https://your-random-url.ngrok.io\n")
    
    proc = subprocess.Popen(["ngrok", "http", "5000"])
    return proc

def print_wifi_ip():
    """Show local network IP."""
    import socket
    try:
        # Get local IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        print("\n" + "="*60)
        print("📡 LAN Access:")
        print(f"   http://{ip}:5000")
        print("="*60)
    except:
        pass

def help():
    print("""
🚀 Login App Host Script

Commands:
    python3 host.py              Start locally only
    python3 host.py --cloudflare Start with Cloudflare Tunnel (FREE!)
    python3 host.py --ngrok      Start with ngrok (requires signup)
    python3 host.py --help      Show this help

🌐 Free Internet Access:

Option 1: Cloudflare Tunnel (RECOMMENDED)
- 100% free
- No account needed
- Uses trycloudflare.com subdomain
- Command: python3 host.py --cloudflare

Option 2: ngrok
- Free tier available
- Requires signup at ngrok.com
- Random subdomain
- Command: python3 host.py --ngrok

Option 3: Local Network Only
- No internet access
- Only works on same WiFi
- Command: python3 host.py

📱 Access from Phone:
1. Connect phone to same WiFi
2. Open browser
3. Go to http://YOUR_COMPUTER_IP:5000
   (Find IP: Run 'hostname -I' in terminal)

""")

if __name__ == "__main__":
    args = sys.argv[1:] if len(sys.argv) > 1 else []
    
    if "--help" in args or "-h" in args:
        help()
        sys.exit(0)
    
    flask_proc = start_flask()
    
    # Show LAN IP
    print_wifi_ip()
    
    tunnel_proc = None
    if "--cloudflare" in args:
        tunnel_proc = start_cloudflare_tunnel()
    elif "--ngrok" in args:
        tunnel_proc = start_ngrok()
    else:
        print("\n" + "="*60)
        print("🌐 Want internet access? Run:")
        print("   python3 host.py --cloudflare")
        print("="*60)
    
    print("\n✅ App is running! Press Ctrl+C to stop.\n")
    
    try:
        # Wait for processes
        while True:
            time.sleep(1)
            if flask_proc.poll() is not None:
                print("\n❌ Flask app stopped!")
                break
    except KeyboardInterrupt:
        print("\n\n🛑 Stopping...")
        flask_proc.terminate()
        if tunnel_proc:
            tunnel_proc.terminate()
        print("✅ Stopped!")
