# 🤖 Telegram Bulk Downloader

A Telegram bot that allows you to receive files, store them temporarily, and compress them into a ZIP file for easy download.  

Perfect for organizing and sharing multiple files from Telegram in a single package.  

---

## 🚀 Features

- 📥 Save files sent by the user (documents, photos, videos, audios).  
- 📃 Command `/list` → lists the saved files.  
- 📦 Command `/zip` → compresses and returns all files in a ZIP.  
  - Allows a custom name: `/zip filename.zip`  
- 🧹 Command `/clear` → deletes all temporary files of the user.  
- 🧹 Automatic cleanup → deletes temporary files older than **x minutes (configurable)**.  

---

## ⚙️ Installation

1. Clone the repository or copy the code:  

```bash
   git clone https://github.com/your-username/telegram-zip-bot.git
   cd telegram-bulk-downloader
```

2. Create and activate a virtual environment (optional but recommended):

```bash
   python -m venv venv
   . venv/bin/activate # Linux
   . venv\Scripts\activate # Windows
```

3. Install the required dependencies:

```bash
    pip install -r requirements.txt
```

## 🔑Configuracion

1. Create a bot on Telegram using [@BotFather](https://t.me/BotFather) and obtain your **API Token**.
2. Copy the .env.template file to .env:

```bash
    cp .env.template .env
```

3. Add your API Key and configure the cleanup time for temporary files.

## Usage

Run the bot:

```bash
    python ./bot.py
```

Now you can interact with your bot on Telegram:

- /start → shows help.

- Send it files (documents, photos, videos, audios).

- /list → lists the files you uploaded.

- /zip → generates a ZIP file with all your files and sends it back.

- /zip filename.zip → generates a ZIP with a custom name.

- /clear → removes all your temporary files.

⚠️ Files are only stored for x minutes (configurable) if not used (automatic cleanup).

### 🧹 Automatic Cleanup

The bot runs a job every 5 minutes that checks each user’s folder inside temp/ and deletes those older than x minutes (configurable).

This prevents files from taking up unnecessary space.

## 🛠️ Dependencies

python-telegram-bot

python-dotenv

Python >=3.9

## Limitations

Due to Telegram API limitations, the bot cannot send files larger than **50 MB** with the free API, and up to **2 GB** with the paid API.
