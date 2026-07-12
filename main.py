import json
import re
import os
import sys
import nltk
from nltk.corpus import wordnet as wn

# To silently download the WordNet database in the background
nltk.download("wordnet",quiet=True)


def load_adjectives_json(file_name="adjectives.json"):
    """It securely uploads the JSON dictionary file."""
    try:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(script_dir, file_name)

        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"The {file_path} file was not found!", file=sys.stderr) 
        return{}
    except json.JSONDecodeError:
        print(f"The {file_path} file is not a valid JSON file!", file=sys.stderr) 
        return {}
    

def count_syllables(word):
    """It estimates the number of basic syllables for English words."""
    word = word.lower()
    if word.endswith("e"):
        word = word[:-1]

    vowels = re.findall(r'[aeiouy]+', word)
    return max(1, len(vowels))


def generate_fallback(adj):
    """If it's not in the dictionary or WordNet, it generates a form according to English language rules."""
    syllables=count_syllables(adj)

    # 1 Syllable or 2 Syllables ending in 'y'
    if syllables == 1 or (syllables==2 and adj.endswith("y")):

        # Case A: If the adjective ends in 'y'
        if adj.endswith("y"):
            if len(adj) > 1 and adj[-2] in "aeiou":
                return adj + "er", adj + "est"
            base=adj[:-1]+"i"
            return base+"er", base+"est"
        
        # Case B: If the adjective ends in 'e'
        elif adj.endswith("e"):
            return adj+"r",adj+"st"
        
        # Case C: Consonant + Single Vowel + Consonant rule (CVC)
        elif len(adj)>=3 and adj[-1] not in "aeiou" and adj[-2] in "aeiou" and adj[-3] not in "aeiou":
            if adj[-1] not in "wxy":
                return adj+adj[-1]+"er", adj+adj[-1]+"est"

        # Case D: Standard short adjectives 
        return adj+"er", adj+"est"
    
    # 2+ Syllables (Long Adjectives)
    else:
        return f"more {adj}", f"most {adj}"


def get_comparative_superlative(adjs,data_dict):
    """It processes the adjective list, finds the most accurate forms, and returns them."""
    
    results = {}

    #-1-Is it directly available in the ready-made dictionary?
    for adj in adjs:
        if adj in data_dict:
            results[adj] = (data_dict[adj][0], data_dict[adj][1])
            continue

        #-2-We search for related terms on Wordnet.
        synsets=wn.synsets(adj, pos=wn.ADJ)
        wordnet_forms=[]

        if synsets:
            for syn in synsets:
                for lemma in syn.lemmas():
                    form=lemma.name().replace("_"," ")
                    if form not in wordnet_forms and form!=adj:
                        wordnet_forms.append(form)

        if adj.endswith("y") and not (len(adj) > 1 and adj[-2] in "aeiou"):
            base = adj[:-1] + "i"
        elif adj.endswith("e"):
            base = adj[:-1]
        else:
            base = adj

        er_forms=[f for f in wordnet_forms if f.startswith(base) and f.endswith("er")]
        est_forms=[f for f in wordnet_forms if f.startswith(base) and f.endswith("est")]

        #-3-Rescue Plan: If it's not in the dictionary, we'll consult English language rules.
        comp_form=(er_forms[0] if er_forms else generate_fallback(adj)[0])
        superl_form=(est_forms[0] if est_forms else generate_fallback(adj)[1])
        results[adj]=(comp_form,superl_form)

    return results


def main():
    # Load the dictionary data
    adjectives_dict=load_adjectives_json()

    user_input=input("Enter the adjectives separated by commas:")
    
    if not user_input.strip():
        print("No data was entered!")
        return
    
    # Clean spaces, ignore empty entries, and normalize to lowercase
    adjs=[adj.strip().lower() for adj in user_input.split(",") if adj.strip()]

    processed_data= get_comparative_superlative(adjs,adjectives_dict)

    # Display perfectly aligned table output
    print(f"\n{'Adjective':<25}{'Comparative':<25}{'Superlative':<25}")
    print("-" * 75)

    for adj, (comp, sup) in processed_data.items():
        print(f"{adj:<25}{comp:<25}{sup:<25}")


if __name__=="__main__":
    main()
