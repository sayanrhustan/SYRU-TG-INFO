# SYRU INFO HUNTER

**Telegram + Phone + Country OSINT tool for Termux**
⚡ **Powered by Sayan Rhustan**

---

## ✨ Features

- ✅ TG username → name, ID, username (auto phone detect)
- ✅ Phone → country 🇮🇳, carrier, region, circle
- ✅ Chain: TG → phone → country (auto or manual)
- ✅ 60+ country flags
- ✅ Retry logic + error handling
- ✅ Beautiful boxed output
- ✅ Spinner animation
- ✅ CLI args + interactive menu
- ✅ `--json` / `--save` output modes
- ✅ `--no-color` for piping

---

## 🚀 Install (Termux)

```bash
pkg update && pkg upgrade -y
pkg install python git -y
git clone https://github.com/sayanrhustan/SYRU-TG-INFO.git
cd SYRU-TG-INFO
pip install -r requirements.txt
python syru.py
