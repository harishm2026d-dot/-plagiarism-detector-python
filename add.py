from difflib import SequenceMatcher

# Open and read both text files
with open("demo1.txt") as one_file, open("demo2.txt") as two_file:
    data_file1 = one_file.read()
    data_file2 = two_file.read()

    # Calculate the similarity ratio
    matches = SequenceMatcher(None, data_file1, data_file2).ratio()
    result = matches * 100

    # Print the percentage
    print(f"The plagiarized content is {result}%")
