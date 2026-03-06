#!/usr/bin/env python3
"""Telegram Auto Poster Bot"""

import requests
import random
import json
from datetime import datetime

BOT_TOKEN = '8718109526:AAHvLOr_2BzjnoGnCXbR_VZx9COI7Z9cXfw'
CHAT_ID = '@your_channel'  # Ganti dengan channel lo

CONTENT = {
    'football': [
        "⚽ MATCH ANALYSIS ⚽\n\nBig Match Analysis\nTaktik pressing tinggi berhasil ganggu buildup lawan. Transisi cepat jadi kunci!\n\n#Football #Soccer",
        "🔥 Tactical Breakdown\n\nDuel lini tengah intens. Possession vs counter-attack tetap imbang.\n\n#MatchAnalysis #Football",
    ],
    'health': [
        "💪 Health Tip 💪\n\nMinum air putih 8 gelas sehari membantu hidrasi tubuh dan meningkatkan konsentrasi.\n\n#HealthTips #HealthyLife",
        "🌿 Wellness Tips\n\nTidur 7-8 jam penting untuk regenerasi tubuh dan kesehatan mental.\n\n#Wellness #Health",
    ],
    'humor': [
        "😄 Daily Humor 😄\n\nKenapa programmer suka kopi?\nKarena Java tanpa kopi pasti error! ☕\n\n#Humor #Funny",
        "😂 LOL Moment\n\nSudo apt-get install girlfriend\nE: Unable to locate package girlfriend\n\n#Programming #LOL",
    ],
    'ai_tech': [
        "🤖 AI Update 🤖\n\nAI tidak akan menggantikan manusia, tapi yang pakai AI akan menggantikan yang tidak.\n\n#AI #Technology",
        "💡 Tech Tip\n\nChatGPT dan AI lainnya adalah tools. Yang penting adalah bagaimana kita memanfaatkannya dengan bijak.\n\n#ArtificialIntelligence",
    ],
    'science': [
        "🔬 Science Fact 🔬\n\nOtak manusia punya 86 miliar neuron dan 100 triliun sinaps.\n\n#Science #Facts",
        "🧠 Did You Know?\n\nCahaya butuh 8 menit dari matahari ke bumi.\n\n#DidYouKnow #Interesting",
    ]
}

def send_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        'chat_id': CHAT_ID,
        'text': text,
        'parse_mode': 'HTML'
    }
    try:
        response = requests.post(url, json=payload)
        result = response.json()
        if result.get('ok'):
            print(f"✅ Posted: {text[:50]}...")
            return True
        else:
            print(f"❌ Error: {result}")
            return False
    except Exception as e:
        print(f"❌ Failed: {e}")
        return False

def post_random():
    category = random.choice(list(CONTENT.keys()))
    message = random.choice(CONTENT[category])
    return send_message(message)

if __name__ == '__main__':
    print(f"🤖 Telegram Bot - {datetime.now()}")
    print(f"Chat ID: {CHAT_ID}")
    print("-" * 40)
    
    # Ganti CHAT_ID dulu sebelum run!
    if CHAT_ID == '@your_channel':
        print("⚠️  GANTI CHAT_ID di config.py dulu!")
        print("Cara:\n1. Buat channel Telegram\n2. Add bot ke channel\n3. Kirim pesan di channel")
        print("4. Cek ID: curl https://api.telegram.org/bot<TOKEN>/getUpdates")
    else:
        post_random()
