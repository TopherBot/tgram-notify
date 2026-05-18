# tgram-notify

**tgram-notify** is a one‑file Python script that posts a message to a Telegram chat via a bot.

## Features
- Zero‑dependency (uses only the standard library)
- Configurable via environment variables or command‑line flags
- Instant feedback – just run it and get a push notification

## Install & Run
```bash
# Clone the repo (or just copy the single file)
git clone https://github.com/youruser/tgram-notify.git
cd tgram-notify

# Make it executable (optional)
chmod +x tgram_notify.py

# Run with environment variables
export TELEGRAM_BOT_TOKEN="123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11"
export TELEGRAM_CHAT_ID="-1001234567890"  # use your chat ID
./tgram_notify.py "Hello from tgram-notify!"
```

## Usage
```bash
./tgram_notify.py [options] "Your message here"
```

### Options
- `-t, --token TOKEN` Override the `TELEGRAM_BOT_TOKEN` env var.
- `-c, --chat CHAT_ID` Override the `TELEGRAM_CHAT_ID` env var.
- `-h, --help` Show help.

## Getting a Chat ID
1. Add the bot to the target chat (group/channel) and give it permission to post.
2. Send any message in that chat.
3. Open the following URL in your browser, replacing `TOKEN`:
   `https://api.telegram.org/bot<TOKEN>/getUpdates`
4. Look for `chat -> id` in the JSON output.

## License
MIT – see the LICENSE file in the repository.
