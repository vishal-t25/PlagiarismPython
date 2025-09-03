from difflib import SequenceMatcher

with open('demo1.txt') as file1, open('demo2.txt') as file2:
    dataFile1 = file1.read()
    dataFile2 = file2.read()
    matches = SequenceMatcher(None, dataFile1, dataFile2).ratio()

print(f"\nThe plagiarized content is {matches *100}%\n")    