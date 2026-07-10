

import sys
import os
from PIL import Image
import pytesseract


def recognize_text(image_path: str):

    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")

    image = Image.open(image_path)


    processed = image.convert("L")

    full_text = pytesseract.image_to_string(processed).strip()


    details = pytesseract.image_to_data(processed, output_type=pytesseract.Output.DICT)

    word_data = []
    for word, conf in zip(details["text"], details["conf"]):
        word = word.strip()
        conf = int(conf) if str(conf).lstrip("-").isdigit() else -1
        if word and conf >= 0:
            word_data.append((word, conf))

    return full_text, word_data


def display_results(image_path: str, full_text: str, word_data: list):
    print("=" * 60)
    print(f"Image analyzed: {image_path}")
    print("=" * 60)

    print("\n--- Recognized Text ---\n")
    print(full_text if full_text else "(No text detected)")

    if word_data:
        avg_conf = sum(c for _, c in word_data) / len(word_data)
        high_conf = [w for w, c in word_data if c >= 80]
        low_conf = [w for w, c in word_data if c < 50]

        print("\n--- Recognition Stats ---")
        print(f"Words detected:        {len(word_data)}")
        print(f"Average confidence:    {avg_conf:.1f}%")
        print(f"High-confidence words: {len(high_conf)} (>= 80%)")
        print(f"Low-confidence words:  {len(low_conf)} (< 50%)")

        if low_conf:
            print(f"\nWords the model was less sure about: {', '.join(low_conf[:10])}")
    print("=" * 60 + "\n")


def main():

    default_sample = "sample_input.png"
    image_path = sys.argv[1] if len(sys.argv) > 1 else default_sample

    try:
        full_text, word_data = recognize_text(image_path)
        display_results(image_path, full_text, word_data)
    except FileNotFoundError as e:
        print(f"Error: {e}")
        print("Usage: python3 image_text_recognition.py <path_to_image>")


if __name__ == "__main__":
    main()