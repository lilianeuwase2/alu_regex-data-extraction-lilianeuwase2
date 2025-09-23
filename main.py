import re

def find_emails(text: str) -> list:
    """extracts emails"""
    pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    return re.findall(pattern, text)


def find_urls(text: str) -> list:
    pattern = r'https?://(?:www\.)?[A-Za-z0-9.-]+\.[A-Za-z]{2,}(?:/[^\s]*)?'
    return re.findall(pattern, text)


def find_phone_numbers(text: str) -> list:
    pattern = r'\(?\d){3}\)?[-.s}]\d{3}[-.\s]\d{4}'
    return re.findall(pattern, text)


def find_hashtags(text: str) -> list:
    pattern = r'#\w+'
    return re.findall(pattern, text)


def find_currency(text: str) -> list:
    pattern = r'\$\d{1,3}(?:,\d{3})*(?:\.\d{2})?'
    return re.findall(pattern, text)


def get_text_from_user():
    print("\n Enter your text :")
    lines = []

    while True:
        line = input()
        if line == "":
            break
        line.append(line)

    return "\n".join(lines)


def main():
    print("Welcome to the regex data extraction tool")

    while True:
        print("\n " + "="*50)
        print("REGEX DATA EXTRACTION TOOL")
        print("="*50)
        print("1. Extract data from text")
        print("2. use sample text")
        print("3. Exit")

        choice = input("\nEnter your choice(1-3): ").strip()
        if choice == "1":
            text = get_text_from_user()
            if text.strip():
                emails = find_emails(text)
                urls = find_urls(text)
                phone_numbers = find_phone_numbers(text)
                hashtags = find_hashtags(text)
                currency = find_currency(text)

                print("\EXTRACTION RESULTS:")
                print("="*40)
                print(f"Emails: {emails}")
                print(f"URLs: {urls}")
                print(f"Phone numbers: {phone_numbers}")
                print(f"Hashtags: {hashtags}")
                print(f"Currency: {currency}")

            else:
                print("No text entered")

        elif choice == "2":
            sample_text = "you can contact me at j.don@example.con or call 123-456-7890. visit https://www.example.com . price for the product is 19.9$ #hashtag "
            print("using sample text:")
            print(f"'{sample_text}'")

            emails = find_emails(sample_text)
            urls = find_urls(sample_text)
            phone_numbers = find_phone_numbers(sample_text)
            hashtags = find_hashtags(sample_text)
            currency = find_currency(sample_text)

            print("\EXTRACTION RESULTS:")
            print("="*40)
            print(f"Emails: {emails}")
            print(f"URLs: {urls}")
            print(f"Phone numbers: {phone_numbers}")
            print(f"Hashtags: {hashtags}")
            print(f"Currency: {currency}")

        elif choice == "3":
            print("Thank you for using regex data extraction tool")
            break

        else:
            print("Invalid choice! please enter 1, 2, or 3.")

        if choice != "3":
            cont = input("\nPress Enter to continue or 'q' to quit: ").strip().lower()
            if cont == "q":
                print("Thank you for using regex data extraction tool")
                break

if __name__ == "__main__":
    main()



