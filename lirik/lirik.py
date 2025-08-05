import time
import sys
from threading import Lock

print_lock = Lock()

COLOR_MAP = {
    '🌸': (255, 105, 180),
    '💎': (0, 255, 255),
    '💖': (255, 0, 0),
    '🌏': (0, 128, 0),
    '💄': (255, 182, 193),
    '🔥': (255, 69, 0),
    '💌': (255, 192, 203),
    '💫': (255, 255, 255),
}

def get_target_color(text):
    for c in reversed(text):
        if c in COLOR_MAP:
            return COLOR_MAP[c]
    return (255, 255, 255)

def animate_text(text, delay_per_char=0.1):
    with print_lock:
        text = text.strip('\n')
        target_color = get_target_color(text)
        total_chars = len(text)
        start_time = time.time()

        sys.stdout.write("\0337")
        sys.stdout.flush()

        while True:
            elapsed = time.time() - start_time
            current_char = int(elapsed // delay_per_char)

            if current_char >= total_chars:
                break

            line = []
            for i in range(current_char + 1):
                time_since = max(elapsed - i * delay_per_char, 0)
                ratio = time_since / (total_chars * delay_per_char - i * delay_per_char + 1e-6)
                ratio = max(0, min(ratio, 1))

                r = int(255 - (255 - target_color[0]) * ratio)
                g = int(255 - (255 - target_color[1]) * ratio)
                b = int(255 - (255 - target_color[2]) * ratio)

                line.append(f"\033[38;2;{r};{g};{b}m{text[i]}\033[0m")

            sys.stdout.write("\0338\033[2K")
            sys.stdout.write("".join(line))
            sys.stdout.flush()
            time.sleep(delay_per_char / 3)

        sys.stdout.write("\0338\033[2K")
        sys.stdout.write("".join([
            f"\033[38;2;{target_color[0]};{target_color[1]};{target_color[2]}m{c}\033[0m"
            for c in text
        ]) + "\n\n")
        sys.stdout.flush()

def sing_song():
    lyrics = [
        ("Karna kamu cantik 🌸", 0.9),
        ("kan kuberi segalanya 💎 apa yang kupunya", 0.09),
        ("dan Hatimu baik 💖", 1.5),
        ("sempurnalah duniaku 🌏 saat kau di sisiku", 0.10),
        ("bukan karna make up 💄 di wajahmu", 0.9),
        ("atau lipstik merah 🔥 itu", 0.09),
        ("lembut hati tutur kata 💌", 0.08),
        ("terciptalah cinta yang 💫 kupuja", 0.10),
    ]

    for lyric_text, pause_after in lyrics:
        animate_text(lyric_text)
        time.sleep(pause_after)  # delay SEBELUM lanjut ke lirik berikutnya

if __name__ == "__main__":
    sing_song()
