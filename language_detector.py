
def detect_language(text):

    # Malayalam Unicode range: U+0D00 to U+0D7F
    # Devanagari Unicode range: U+0900 to U+097F

    malayalam_count = 0
    hindi_count = 0

    for char in text:

        if '\u0D00' <= char <= '\u0D7F':
            malayalam_count += 1

        elif '\u0900' <= char <= '\u097F':
            hindi_count += 1

    if malayalam_count > hindi_count:
        return "Malayalam"

    elif hindi_count > malayalam_count:
        return "Hindi"

    else:
        return None
