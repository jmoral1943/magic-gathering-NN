import urllib.request
import json
import re

print("Fetching Magic: The Gathering card names from Scryfall...")
url = "https://api.scryfall.com/catalog/card-names"

# Scryfall requires a descriptive, custom User-Agent, or it will throw a 400 Bad Request!
headers = {
    'User-Agent': 'Makemore-Dataset-Builder/1.0',
    'Accept': 'application/json'
}

req = urllib.request.Request(url, headers=headers)

try:
    with urllib.request.urlopen(req) as response:
        data = json.loads(response.read().decode())
    
    card_names = data.get("data", [])
    
    # English stop words we want to throw away
    stopwords = {"of", "the", "and", "a", "an", "in", "to", "for", "with", "on", "at", "from", "by", "into", "as", "it", "is", "its", "or"}
    unique_words = set()
    
    for name in card_names:
        # Clean the string: remove apostrophes and punctuation, set to lowercase
        clean_name = re.sub(r'[^a-zA-Z\s]', '', name.lower())
        words = clean_name.split()
        
        for w in words:
            if w not in stopwords and len(w) > 2:
                unique_words.add(w)
                
    # Sort them alphabetically for a clean dataset
    final_list = sorted(list(unique_words))
    
    file_path = 'mtg_names.txt'
    with open(file_path, 'w', encoding='utf-8') as f:
        for w in final_list:
            f.write(w + '\n')
            
    print(f"Success! Saved {len(final_list)} unique MTG words to '{file_path}'.")
    print("You can now feed this directly into your makemore model!")

except urllib.error.HTTPError as e:
    print(f"HTTP Error {e.code}: {e.reason}")
    print("If you still get a 400/403, Scryfall might be temporarily rate-limiting you.")
except Exception as e:
    print(f"An error occurred: {e}")