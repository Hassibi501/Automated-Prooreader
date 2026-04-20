from spellchecker import SpellChecker
import re

spell = SpellChecker()

# Spell checker couldnt correct a lot of words this was the results: [None, None, None, 'save', 'test', 'correct', 'corrected']
# text = "tesst hard-codedded text for spellingcheckker to courrect, and savve records of: misspeliiings' and correcteced suggestion's and the size is 14!"

#Spell checker gave me an incorrect suggestion for "codedded" it was suppose to be "codded", "mis" was supposed ot be "miss" and it couldnt correct "speliiings'"
#text = "tesst hard codedded text for spelling checkker to courrect, and savve records of: mis speliiings' and correcteced suggestion's and the size is 14!"

# Spell checker does not correct grammar mistakes. Results of words it suggested ['corrected', "suggestion's", 'save', 'codded', 'misspellings', 'test', 'correct', 'checker']
text = "tesst hard codeded text for spelling checkker to courrect, and savve records of: misspelliings' and correcteced suggeestion's and the size is 14!"

regexPattern = re.compile("[a-zA-Z'-]+")
words = regexPattern.findall(text)
#print(words)


misspelled = spell.unknown(words)

print(misspelled)

corrected_words = []

for word in misspelled:
    corrected_words.append(spell.correction(word))
    
    
print(corrected_words)
