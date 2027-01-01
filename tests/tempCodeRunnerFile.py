        if new_paragraph.count(word) >= highest_count:
            highest_count = new_paragraph.count(word)
            word_list.append(word)
            most_freq_wrd = (f'"{word_list}", {new_paragraph.count(word)} occurences')