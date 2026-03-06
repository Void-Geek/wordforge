# 🔥 WordForge
### Custom Password Wordlist Generator
WordForge is a Python-based password wordlist generator that creates custom password combinations from user-defined keywords. It generates variations using uppercase/lowercase transformations, numeric permutations, and special characters, making it useful for security research, penetration testing, and password strength analysis. 🔐💻

# ✨ Features

- 🔤 Generate passwords from **custom keywords**
- 🔀 Word **combinations and permutations**
- 🔠 Automatic **uppercase / lowercase variations**
- 🔢 Numeric permutations up to 4 digits
- 🔣 Special character variations
- 🧩 Password patterns including:
  - prefix numbers
  - suffix numbers
  - prefix symbols
  - suffix symbols
  - symbol + word + number
  - number + word + symbol
  - middle insertions
- 📏 Custom **minimum and maximum length filtering**
- 💾 Outputs results to **wordlist.txt**
- 🛑 Stops after **100 million passwords** to prevent excessive file sizes

---

# ⚙️ Installation
Clone the repository:
```bash
git clone https://github.com/yourusername/wordforge.git
cd wordforge
```


# 🚀 Usage
Run the script:
```bash
python wordforge.py
```


Example input:
```
Enter words (comma separated): admin,user,root
Enter minimum length of password: 6
Enter maximum length of password: 12
```

Example output file:
```
wordlist.txt
```


# 🧠 Example Generated Passwords
```
admin123
Admin@1
user!2024
Root#99
@admin1
12user!
ad!min
```

# 📂 Project Structure
```
wordforge/
│
├── wordforge.py
├── README.md
```

# 🛡 Disclaimer
This tool is intended **for educational purposes and authorized security testing only**.
Do **not** use this software against systems without explicit permission.
---
