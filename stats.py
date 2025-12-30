def get_num_words(content):
    splitted_list = content.split()
    return len(splitted_list)

def count_num_characters(content):
    l_content = content.lower()
    ch_dic = {}
    for ch in l_content:
        if(ch in ch_dic):
            ch_dic[ch] = ch_dic[ch] + 1
        else:
            ch_dic[ch] = 1
    return ch_dic

def sort_on(item):
    return item["num"]

def return_sorted_dic(counts):
    result = []
    for ch in counts:
        item = {"char": ch, "num": counts[ch]}
        result.append(item)
    result.sort(key=sort_on, reverse=True)
    return result
