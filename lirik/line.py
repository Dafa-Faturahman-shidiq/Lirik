import time
import sys
from threading import Lock

print_lock = Lock()

COLOR_MAP = {
    '👦': (255, 224, 189),   # Skin tone / soft peach
    '☀️': (255, 215, 0),     # Gold / sunshine
    '🌙': (100, 149, 237),   # Cornflower Blue (malam)
    '🥇': (255, 223, 0),     # Medali emas
    '💘': (255, 105, 180),   # Pink dengan panah (cinta)
    '💔': (178, 34, 34),     # Firebrick red (patah hati)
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
        ("Oh, I still wanna be your favorite booooooyyyyyy 👦", 0.9),
        ("I wanna be the one that makes your day ☀️", 0.4),
        ("The one you think about as you lie awakeeeee 🌙", 0.5),
        ("And I can't wait to be your number, your number one 🥇", 1.3),
        ("I'll be your biggest fan and you'll be mine 💘", 1.2),
        ("But I still wanna break your heart and make you cry 💔", 1.5),
    ]

    for lyric_text, pause_after in lyrics:
        animate_text(lyric_text)
        time.sleep(pause_after)


if __name__ == "__main__":
    sing_song()
