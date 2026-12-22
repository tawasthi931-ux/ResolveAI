import re

def clean_text(text):
    # Convert text to lowercase
    text = text.lower()

    # Remove special characters and numbers
    text = re.sub(r'[^a-z\s]', '', text)

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()

    return text


# Test the function
if __name__ == "__main__":
    sample = "I am facing problems with my MANAGER!!!"
    result = clean_text(sample)

    print("Original text:", sample)
    print("Cleaned text:", result)