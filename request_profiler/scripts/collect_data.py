#!/usr/bin/env python3
"""Data collection script for Indian language datasets"""

import json
import os
from pathlib import Path


# Sample data for 6 Indian languages
SAMPLE_DATA = {
    "hi": [
        "नमस्ते, आप कैसे हैं?",
        "मैं कल आपसे मिलना चाहता हूँ।",
        "भारत एक विशाल देश है।",
        "विज्ञान और प्रौद्योगिकी महत्वपूर्ण हैं।",
        "शिक्षा सभी के लिए आवश्यक है।"
    ],
    "bn": [
        "নমস্কার, আপনি কেমন আছেন?",
        "আমি আগামীকাল আপনার সাথে দেখা করতে চাই।",
        "ভারত একটি বিশাল দেশ।",
        "বিজ্ঞান এবং প্রযুক্তি গুরুত্বপূর্ণ।",
        "শিক্ষা সবার জন্য প্রয়োজন।"
    ],
    "ta": [
        "வணக்கம், நீங்கள் எப்படி இருக்கிறீர்கள்?",
        "நாளை நீங்களை சந்திக்க விரும்புகிறேன்.",
        "இந்தியா ஒரு பெரிய நாடு.",
        "அறிவியல் மற்றும் தொழில்நுட்பம் முக்கியம்.",
        "கல்வி அனைவருக்கும் தேவை."
    ],
    "te": [
        "నమస్కారం, మీరు ఎలా ఉన్నారు?",
        "నేను రేపు మీకు కలగాలనుకుంటున్నాను.",
        "భారతదేశం ఒక పెద్ద దేశం.",
        "శాస్త్రం మరియు సాంకేతికత ముఖ్యం.",
        "విద్య అందరికి అవసరం."
    ],
    "kn": [
        "ನಮಸ್ಕಾರ, ನೀವು ಹೇಗಿದ್ದೀರಿ?",
        "ನಾನು ನಾಳೆ ನಿಮ್ಮನ್ನು ಭೇಟಿ ಮಾಡಲು ಬಯಸುವೆ.",
        "ಭಾರತ ಒಂದು ದೊಡ್ಡ ದೇಶ.",
        "ವಿಜ್ಞಾನ ಮತ್ತು ತಂತ್ರಜ್ಞಾನ ಮುಖ್ಯ.",
        "ಶಿಕ್ಷಣ ಎಲ್ಲರಿಗೂ ಅಗತ್ಯ."
    ],
    "as": [
        "নমস্কাৰ, আপুনি কেনেকৈ আছে?",
        "মই কালি আপোনাক লগা হ'ব বিচাৰি আছো।",
        "ভাৰত এখন ডাঙৰ দেশ।",
        "বিজ্ঞান আৰু পযুক্তি গুৰুত্বপূর্ণ।",
        "শিক্ষা সকলোৰে বাবে প্ৰয়োজনীয়."
    ]
}


def collect_samples(output_path: str = "data/raw/indian_languages/"):
    """Collect and save language samples"""
    Path(output_path).mkdir(parents=True, exist_ok=True)
    
    for lang, samples in SAMPLE_DATA.items():
        lang_file = Path(output_path) / f"{lang}.jsonl"
        with open(lang_file, "w", encoding="utf-8") as f:
            for sample in samples:
                json.dump({"text": sample, "language": lang}, f, ensure_ascii=False)
                f.write("\n")
        print(f"Saved {len(samples)} samples for {lang}")
    
    return SAMPLE_DATA


def main():
    """Main function"""
    print("Collecting Indian language samples...")
    collect_samples()
    print("Data collection complete!")


if __name__ == "__main__":
    main()
