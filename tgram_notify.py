#!/usr/bin/env python3
"""tgram-notify – send a quick message to a Telegram chat.

Usage:
    tgram_notify.py [options] "Message text"

Options:
    -t, --token TOKEN   Telegram bot token (overrides $TELEGRAM_BOT_TOKEN)
    -c, --chat CHAT_ID  Telegram chat ID (overrides $TELEGRAM_CHAT_ID)
    -h, --help          Show this help message.

Environment variables (if not overridden):
    TELEGRAM_BOT_TOKEN
    TELEGRAM_CHAT_ID
"""

import sys
import os
import argparse
import urllib.parse
import urllib.request
import json

def parse_args():
    parser = argparse.ArgumentParser(description='Send a Telegram message via a bot.')
    parser.add_argument('message', nargs='*', help='Message text (if omitted, reads from stdin)')
    parser.add_argument('-t', '--token', help='Telegram bot token')
    parser.add_argument('-c', '--chat', help='Telegram chat ID')
    return parser.parse_args()

def get_token(args):
    return args.token or os.getenv('TELEGRAM_BOT_TOKEN')

def get_chat_id(args):
    return args.chat or os.getenv('TELEGRAM_CHAT_ID')

def read_message(args):
    if args.message:
        return ' '.join(args.message)
    # fallback: read from stdin
    return sys.stdin.read().strip()

def send_message(token, chat_id, text):
    if not token or not chat_id:
        sys.stderr.write('Error: Bot token and chat ID must be provided.\n')
        sys.exit(1)
    data = urllib.parse.urlencode({
        'chat_id': chat_id,
        'text': text,
        'parse_mode': 'HTML'
    }).encode('utf-8')
    url = f'https://api.telegram.org/bot{token}/sendMessage'
    req = urllib.request.Request(url, data=data)
    with urllib.request.urlopen(req) as response:
        resp_data = response.read().decode('utf-8')
        result = json.loads(resp_data)
        if not result.get('ok'):
            sys.stderr.write(f"Telegram API error: {result}\n")
            sys.exit(1)
        return result

def main():
    args = parse_args()
    token = get_token(args)
    chat_id = get_chat_id(args)
    text = read_message(args)
    if not text:
        sys.stderr.write('Error: No message text provided.\n')
        sys.exit(1)
    result = send_message(token, chat_id, text)
    print('Message sent successfully.')

if __name__ == '__main__':
    main()
