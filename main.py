from stats import word_count
from stats import char_count
from stats import sort_char_count_dict
import sys

#def get_filepath():
#	filepath = "books/frankenstein.txt"
#	return filepath

def get_book_txt(filepath):
	file_contents = ""
	numwords = 0
	with open(filepath) as f:
		file_contents = f.read()
#	print(f"The Book: {file_contents}")
	return file_contents

def main():
#	filepath = get_filepath()
#	file_contents = get_book_txt(filepath)
#	numwords = word_count(file_contents)
#	print("Found", numwords, "total words")
	
	if len(sys.argv) != 2:
		print("Usage: python3 main.py <path_to_book>")
		sys.exit(1)
	
	filepath = sys.argv[1]
		
	 # Read file content
	try:
		with open(filepath) as f:
			file_contents = f.read()
	except FileNotFoundError:
		print(f"Error: File not found at {filepath}")
		sys.exit(1)

	
	numchar = char_count(file_contents)
#	print(numchar)
	sorted_list = sort_char_count_dict(numchar)
	alpha_sorted_list = [item for item in sorted_list if item["char"].isalpha()]

#	print(sorted_list)
	#print(alpha_sorted_list)

	for item in alpha_sorted_list:
		print(f"{item['char']}: {item['num']}")

main()



