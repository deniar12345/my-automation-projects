#!/usr/bin/env python3
"""Konten Analisis Pertandingan Sepakbola"""

import random

MATCH_ANALYSES = [
    {
        'match': 'Premier League Classic',
        'analysis': 'Taktik pressing tinggi yang diterapkan tim tuan rumah berhasil mengganggu buildup lawan. Transisi cepat dari pertahanan ke serangan menjadi kunci keberhasilan.',
        'score': '2-1'
    },
    {
        'match': 'El Clasico Analysis',
        'analysis': 'Duel di lini tengah sangat intens. Possession football vs counter-attack ternyata masih imbang. Satu kesalahan individu jadi penentu.',
        'score': '1-1'
    },
    {
        'match': 'Champions League Semi',
        'analysis': 'High pressing di menit-menit akhir berbuah hasil. Stamina tim tamu menurun drastis di babak kedua. Substitusi tepat jadi faktor kemenangan.',
        'score': '3-2'
    },
    {
        'match': 'Derby Match',
        'analysis': 'Intensitas tinggi dari menit pertama. Tekanan psikologis derby membuat banyak kesalahan teknis. Set piece jadi senjata ampuh.',
        'score': '2-0'
    },
    {
        'match': 'Title Decider',
        'analysis': 'Tensi tinggi mempengaruhi performa. Kedua tim bermain hati-hati. Gol tunggal dari individual brilliance memutuskan juara.',
        'score': '1-0'
    },
    {
        'match': 'Relegation Battle',
        'analysis': 'Pertandingan hidup mati. Kedua tim all-out attack. Defense yang lebih solid menentukan siapa yang lolos degradasi.',
        'score': '2-1'
    },
    {
        'match': 'Cup Final',
        'analysis': 'Final selalu unpredictable. Mental juara terlihat di menit-menit kritis. Satu momen kecil bisa ubah sejarah.',
        'score': '1-1 (AET)'
    }
]

def get_football_content():
    """Generate konten analisis sepakbola"""
    match = random.choice(MATCH_ANALYSES)
    
    templates = [
        f"⚽ MATCH ANALYSIS ⚽\n\n{match['match']}\nFinal Score: {match['score']}\n\n{match['analysis']}\n\nTaktik menarik yang patut diapresiasi!",
        
        f"🔥 BIG MATCH REVIEW 🔥\n\n{match['match']}\nFT: {match['score']}\n\n💡 {match['analysis']}\n\nSetuju?",
        
        f"📊 Tactical Breakdown 📊\n\n{match['match']} [{match['score']}]\n\n{match['analysis']}\n\nTaktik mana yang paling efektif menurut kalian?"
    ]
    
    return random.choice(templates)

if __name__ == '__main__':
    print(get_football_content())
