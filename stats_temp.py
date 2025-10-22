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
	#sort dict by values (ascending order)
	sorted_items = sorted(char_counts.items(), reverse=True)

	#Convert each tuple (key, value) into a dictionary
	sorted_list = {k: v for k, v in sorted_items.items() if k.isalpha()}

	return sorted_list

