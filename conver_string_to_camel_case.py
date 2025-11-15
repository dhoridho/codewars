# https://www.codewars.com/kata/517abf86da9663f1d2000003/train/python


def to_camel_case(text):
    capital_next = False
    camel = ""
    for char in text:
        if not char.isalpha() and len(camel) != 0:
            capital_next = True
            continue
        elif capital_next:
            camel += char.upper()
            capital_next = False
        else:
            camel += char
            
    print(camel)
    return camel



# =============================================================================

import re # Must import the regular expression module

def to_camel_case(text):
    # Handle the empty string case first
    if not text:
        return ""

    # 1. Use re.split to split the text on ANY character that is NOT a letter or number.
    # The result is a list of only the words.
    words = re.split('[^a-zA-Z0-9]+', text)
    
    print("Print :", words)
    
    # Clean up empty strings that might result from delimiters at the start/end
    words = [word for word in words if word]
    print("Print :", words)
    
    # Check if the list of words is still empty after cleanup
    if not words:
        return ""

    # 2. Transform the words:
    #    - The first word (words[0]) is kept as is (preserves original capitalization).
    #    - All subsequent words (words[1:]) are capitalized.
    
    camel_cased_words = [words[0]] + [word.capitalize() for word in words[1:]]
    print("Print :", camel_cased_words)
    
    # 3. Join the words back together with an empty separator
#     return "".join(camel_cased_words)


# =============================================================================

def to_camel_case(text):
    # Handle empty input
    if not text:
        return ""
    
    print("Print :", text)
    
    # 1. Standardize ALL non-alphabetic delimiters to a single hyphen ('-')
    standardized_text = ""
    for char in text:
        # Check if the character is an alphabet letter (A-Z or a-z)
        if char.isalpha():
            standardized_text += char
        else:
            # If it's NOT a letter (it's a delimiter), replace it with a hyphen.
            # We ensure we don't add multiple hyphens in a row.
            if not standardized_text.endswith('-'):
                standardized_text += '-'

    print("Print :", standardized_text)
    
    # 2. Split the standardized string by the single hyphen delimiter
    words = standardized_text.split('-')
    print("Print :", words)
    
    
    # 3. Handle potential empty strings from leading/trailing delimiters
    words = [word for word in words if word]
    
    print("Print :", words)

    # 4. Transform and Join (same best practice logic as before)
    if not words:
        return ""

    # Keep the first word as is, capitalize the rest
    camel_cased_words = [words[0]] + [word.capitalize() for word in words[1:]]
    
    print("Print :", camel_cased_words)
    
#     return "".join(camel_cased_words)


# =============================================================================

def to_camel_case(text):
    return text[:1] + text.title()[1:].replace('_', '').replace('-', '')

def to_camel_case(text):
    removed = text.replace('-', ' ').replace('_', ' ').split()
    if len(removed) == 0:
        return ''
    return removed[0]+ ''.join([x.capitalize() for x in removed[1:]])