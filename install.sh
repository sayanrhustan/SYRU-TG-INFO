#!/data/data/com.termux/files/usr/bin/bash
set -e

echo ""
echo "╔════════════════════════════════════════════════╗"
echo "║   SYRU INFO HUNTER — Installer                 ║"
echo "║   Powered by Sayan Rhustan                     ║"
echo "╚════════════════════════════════════════════════╝"
echo ""

echo "[1/5] Updating packages..."
pkg update -y >/dev/null 2>&1 || true
pkg upgrade -y >/dev/null 2>&1 || true

echo "[2/5] Installing Python, Git..."
pkg install -y python git

echo "[3/5] Cloning repository..."
if [ -d "SYRU-TG-INFO" ]; then
    (cd SYRU-TG-INFO && git pull) || true
else
    git clone https://github.com/sayanrhustan/SYRU-TG-INFO.git
fi

echo "[4/5] Entering directory..."
cd SYRU-TG-INFO

echo "[5/5] Installing Python dependencies..."
pip install --upgrade pip >/dev/null 2>&1 || true
pip install -r requirements.txt

chmod +x syru.py run.sh 2>/dev/null || true

echo ""
echo "✅ Installation complete!"
echo ""
echo "Run:"
echo "  cd SYRU-TG-INFO"
echo "  python syru.py"
echo ""
echo "⚡ Powered by Sayan Rhustan"
echo ""
