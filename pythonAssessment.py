def clean_text(text):
    """Helper function to make text lowercase and remove basic punctuation."""
    punctuation = ".,!?;:\"'()-"
    cleaned = text.lower()
    for char in punctuation:
        cleaned = cleaned.replace(char, "")
    return cleaned


def count_specific_word(text, search_word):
    """Count how many times search_word appears in text."""
    # Edge case: empty string or empty search word
    if text == "" or search_word == "":
        return 0

    cleaned = clean_text(text)
    words = cleaned.split()
    target = search_word.lower()

    count = 0
    index = 0
    while index < len(words):
        word = words[index]
        if word == target:
            count += 1
        index += 1

    return count


def identify_most_common_word(text):
    """Find the word that appears most often in text."""
    # Edge case: empty string
    if text.strip() == "":
        return None

    cleaned = clean_text(text)
    words = cleaned.split()

    # Count each word using a standard dictionary
    word_counts = {}
    for word in words:
        if word in word_counts:
            word_counts[word] += 1
        else:
            word_counts[word] = 1

    # Find the word with the highest count
    most_common = None
    highest_count = 0
    for word, count in word_counts.items():
        if count > highest_count:
            highest_count = count
            most_common = word

    return most_common


def calculate_average_word_length(text):
    """Calculate the average length of words, ignoring punctuation."""
    # Edge case: empty string
    if text.strip() == "":
        return 0

    cleaned = clean_text(text)
    words = cleaned.split()

    if len(words) == 0:
        return 0

    total_letters = 0
    for word in words:
        total_letters += len(word)

    average = total_letters / len(words)
    return average


def count_paragraphs(text):
    """Count paragraphs separated by empty lines."""
    # Edge case: empty string returns 1
    if text.strip() == "":
        return 1

    # Paragraphs are separated by two newlines (\n\n)
    paragraphs = text.strip().split("\n\n")
    return len(paragraphs)


def count_sentences(text):
    """Count sentences ending in '.', '!', or '?'."""
    # Edge case: empty string returns 1
    if text.strip() == "":
        return 1

    sentence_count = 0
    for char in text:
        if char == "." or char == "!" or char == "?":
            sentence_count += 1

    # If there is text without ending punctuation, count it as 1 sentence
    if sentence_count == 0:
        return 1

    return sentence_count


# ==========================================
# Main Program Execution
# ==========================================

# 1. Read the news article file into a string variable
file_name = "news_article.txt"

try:
    with open(file_name, "r", encoding="utf-8") as file:
        article_text = file.read()
except FileNotFoundError:
    # Fallback sample text if news_article.txt does not exist yet
    article_text = (
        "Python is great for beginners! It is easy to read and write.\n\n"
        "Many developers use Python every day. Have you tried coding in Python?"
    )

# 2. Run the analysis functions
word_to_find = "Python"

specific_count = count_specific_word(article_text, word_to_find)
common_word = identify_most_common_word(article_text)
avg_length = calculate_average_word_length(article_text)
num_paragraphs = count_paragraphs(article_text)
num_sentences = count_sentences(article_text)

# 3. Display the results
print("Occurrences of '" + word_to_find + "':", specific_count)
print("Most common word:", common_word)
print("Average word length:", round(avg_length, 2))
print("Number of paragraphs:", num_paragraphs)
print("Number of sentences:", num_sentences)