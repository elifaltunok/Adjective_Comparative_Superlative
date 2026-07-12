# Adjective Comparative & Superlative Finder

This Python command-line application allows users to quickly and accurately find the correct comparative (e.g., bigger) and superlative (e.g., biggest) forms of English adjectives. It offers a comprehensive solution by addressing both regular and irregular adjective structures separately.

# Three-Stage Intelligent Search Mechanism
The program uses a hierarchical search system to maximize accuracy:
Custom JSON Dictionary Check: First, it looks in the local adjectives_dict.json file. This step is critical for correctly capturing irregular adjectives in English, such as "good → better → best".
NLTK WordNet Database Query: If the word is not in the JSON file, the program queries NLTK's WordNet database and generates a form using the language's natural structure.
Rule-Based Backup Algorithm: If neither source yields a result, it performs a formula-based calculation by applying standard English grammar rules.

# Comprehensive Grammar Rules and Spelling Exceptions
The backup algorithm correctly handles several important exceptions, taking into account the complex spelling rules of English:
Silent -e Rule: In words ending in a silent "e" like nice, it directly adds -r / -st instead of doubling the final letter (nicer, finest).
CVC (Consonant-Vowel-Consonant) Rule: In short words like big, fat, it doubles the final consonant, producing forms like bigger, fatter; however, it does not apply this rule to words ending in w, x, and y.
Vowel + Y Rule: In words ending in vowel + "y" like happy, it changes the "y" to "i" (happier); however, in words like coy, grey, the "y" remains as it is (coyer, greyer).

# Installation & Setup

Follow these precise steps to get the environment running on your local machine:

1. Open your terminal** inside the project root directory (`Adjective_Comparative_Superlative`).

2. Activate your pre-existing virtual environment :
   - On Windows (PowerShell):
     bash
     .venv\Scripts\Activate.ps1
     
   - On macOS / Linux:
     bash
     source .venv/bin/activate
     

3. Install the dependencies listed in your requirements file:
   bash
   pip install -r requirements.txt