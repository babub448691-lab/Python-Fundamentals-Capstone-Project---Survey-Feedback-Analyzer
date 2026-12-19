# Project Title: Survey Feedback Analyzer
# Python Fundamentals - Module End Assignment 3

import string

# Step 1: Preloaded feedback data (10 feedbacks)
feedback_data = {
    'S_No': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10 , 11, 12, 13, 14, 15 ],
    'Name': [
        'Ravi', 'Meera', 'Sam', 'Anu', 'Raj',
        'Divya', 'Arjun', 'Kiran', 'Leela', 'Nisha', 'Pushparaj',"babu","badma",
        "kottesh","bhuvana"
    ],
    'Feedback': [
        '   Very GOOD Service!!!',
        'poor support,        not happy   ',
        'GREAT experience! will come again.',
        'okay     okay...',
        '   not    BAD',
        'Excellent care, excellent staff!',
        'good food and good ambience!',
        'Poor response and poor handling of issue',
        'Satisfied. But could be better.',
        'Good support... quick service.'
        'good'
        'nice',
        'good one',
        'good service and maintains',
        'good service'
    ],
    'Rating': [5, 2, 5, 3, 2, 5, 4, 1, 3, 4,5,5,5,5,5]
}


# Step 2: Get additional feedbacks from the user
def add_more_feedbacks(data):
    while True:
        try:
            number_to_add = int(input("\nHow many more feedbacks do you want to add? "))
            if number_to_add < 0:
                print("Please enter zero or a positive number.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a whole number.")

    for _ in range(number_to_add):
        print(f"\nEnter details for feedback {len(data['S_No']) + 1}:")

        name = input("Name: ").strip()
        while not name:
            print("Name cannot be empty.")
            name = input("Name: ").strip()

        feedback = input("Written feedback: ").strip()
        while not feedback:
            print("Feedback cannot be empty.")
            feedback = input("Written feedback: ").strip()

        while True:
            try:
                rating = int(input("Rating (1-5): "))
                if 1 <= rating <= 5:
                    break
                print("Rating must be between 1 and 5.")
            except ValueError:
                print("Invalid rating. Enter a number from 1 to 5.")

        # Automatically assign the next serial number
        next_serial_number = len(data['S_No']) + 1

        data['S_No'].append(next_serial_number)
        data['Name'].append(name)
        data['Feedback'].append(feedback)
        data['Rating'].append(rating)


# Step 3: Clean all feedback text
def clean_feedback(text):
    # Remove the punctuation marks specified in the assignment
    for punctuation_mark in ".,!?":
        text = text.replace(punctuation_mark, "")

    # Convert repeated whitespace into one space, trim, and lowercase
    text = " ".join(text.split())
    return text.lower()


def clean_all_feedbacks(data):
    data['Feedback'] = [
        clean_feedback(feedback) for feedback in data['Feedback']
    ]


# Step 4: Count how many feedback entries contain a given word
def count_word_in_feedbacks(word):
    search_word = word.strip().lower()
    if not search_word:
        return 0

    count = 0
    for feedback in feedback_data['Feedback']:
        words = feedback.split()
        if search_word in words:
            count += 1
    return count


# Step 5: Display final summary and insights
def display_summary(data):
    print("\n" + "=" * 60)
    print("FINAL CLEANED FEEDBACK DATA")
    print("=" * 60)
    print(data)

    print("\nWORD COUNT INSIGHTS")
    print("-" * 30)
    print(f"Feedbacks containing 'good': {count_word_in_feedbacks('good')}")
    print(f"Feedbacks containing 'poor': {count_word_in_feedbacks('poor')}")
    print(
        "Feedbacks containing 'excellent': "
        f"{count_word_in_feedbacks('excellent')}"
    )

    average_rating = sum(data['Rating']) / len(data['Rating'])
    print(f"\nAverage rating: {average_rating:.2f} / 5")

    # Find the feedback with the greatest number of words
    longest_index = max(
        range(len(data['Feedback'])),
        key=lambda index: len(data['Feedback'][index].split())
    )
    longest_feedback = data['Feedback'][longest_index]
    longest_word_count = len(longest_feedback.split())

    print("\nLongest feedback:")
    print(f"Name: {data['Name'][longest_index]}")
    print(f"Feedback: {longest_feedback}")
    print(f"Word count: {longest_word_count}")

    # Collect unique words across all cleaned feedback entries
    unique_words = set()
    for feedback in data['Feedback']:
        unique_words.update(feedback.split())

    print("\nUnique words used across all feedbacks:")
    print(sorted(unique_words))
    print(f"Total unique words: {len(unique_words)}")

    # Optional: Sort feedback entries by rating (highest to lowest)
    print("\nFEEDBACKS SORTED BY RATING (HIGHEST TO LOWEST)")
    print("-" * 50)
    sorted_entries = sorted(
        zip(data['S_No'], data['Name'], data['Feedback'], data['Rating']),
        key=lambda entry: entry[3],
        reverse=True
    )

    for serial_no, name, feedback, rating in sorted_entries:
        print(
            f"S_No: {serial_no} | Name: {name} | "
            f"Rating: {rating} | Feedback: {feedback}"
        )


# Main program
def main():
    print("=" * 60)
    print("             SURVEY FEEDBACK ANALYZER")
    print("=" * 60)

    add_more_feedbacks(feedback_data)
    clean_all_feedbacks(feedback_data)
    display_summary(feedback_data)


if __name__ == "__main__":
    main()
