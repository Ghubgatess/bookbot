def word_count(file_contents):
	numwords = len(file_contents.split())
	return numwords
#        print("Found", numwords, "total words")
def char_count(file_contents):
	file_contents = file_contents.lower()

	char_counts = {}

	for char in file_contents:
		if char in char_counts:
			char_counts[char] += 1
		else:
			char_counts[char] = 1
	return char_counts

def sort_char_count_dict(char_counts):
# Convert dictionary to list of {'char': key, 'num': value}
	char_list = [{"char": c, "num": n} for c, n in char_counts.items()]

# Sort the list by 'num' in descending order
	sorted_list = sorted(char_list, key=lambda x: x['num'], reverse=True)

	return sorted_list


