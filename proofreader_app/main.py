from spellchecker import SpellChecker

spell = SpellChecker()

misspelled = spell.unknown(['morning', 'hapenning', "tommorow", "happy"])

for word in misspelled:
    spell.correction(word)
    
print(misspelled)
