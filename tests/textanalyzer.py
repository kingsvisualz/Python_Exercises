paragraph = """Morning commutes go smoother when you prep the night before. Laying out clothes, packing your bag, and setting out your keys cuts down on rushed decisions before you even leave the house. That small buffer turns a stressful scramble into a predictable routine."""

# Most frequent word: Loop through your list of words, count how many times each word appears using a dictionary {word: count}, and find which word shows up the most.

character_count = len(paragraph.replace(" ","").replace(",","").replace(".",""))
character_count_ws = len(paragraph.replace(",","").replace(".",""))
word_count = len(paragraph.split(" "))
total_sentences = paragraph.count(".")
avg_word_len = character_count / word_count
word_list = []
most_freq_wrd = ""
highest_count = 1

new_paragraph = paragraph.replace(",","").replace(".","").lower().split(" ")

for word in new_paragraph:
    if new_paragraph.count(word) > highest_count:
        if new_paragraph.count(word) >= highest_count:
            highest_count = new_paragraph.count(word)
            word_list.append(word)
            most_freq_wrd = (f'"{(word_list)}", {new_paragraph.count(word)} occurences')
        

print(f"""Paragraph
{paragraph}

Character count excluding spaces: {character_count}.
Character count including spaces: {character_count_ws}.
Word count: {word_count}.
Total sentences: {total_sentences}.
Average word length: {round(avg_word_len)} Chars.
Most frequent word: {most_freq_wrd}.""")