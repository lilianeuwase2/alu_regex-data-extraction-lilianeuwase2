import re 
SAMPLE_TEXT = """ 
hello you can contact me at my personal email address: l.uwase@alustudent.com
for more information visit our website at https://www.example.com
my phone number is +254712345678 
the price is $19.99

"""

def find_emails(text:str) -> list:
    pattern = r'[\w.-]+@[\w.-]+\.\w+'
    return re.findall(pattern, text)

def find_urls(text:str) -> list:
    pattern = r'https?://(?:www\.)?[\w.-]+\.\w+(?:/[\w./?=&-]*)?'
    return re.findall(pattern, text)

def find_phone_numbers(text:str) -> list:
    pattern = r'\(?\d)'


def find_hashtags(text:str) -> list:
    pattern = r'#\w+'

def find_currency(text:str) -> list:
    pattern = r'\$\d{1,3}(?:,\d{3})*(?:\.\d{2})?'
    return re.findall(pattern, text)


def main():
    print("starting data extraction")
    emails = find_emails(SAMPLE_TEXT)
    urls = find_urls(SAMPLE_TEXT)
    phones = find_phone_numbers(SAMPLE_TEXT)
    hashtags = find_hashtags(SAMPLE_TEXT)
    currency = find_currency(SAMPLE_TEXT)
    

    print(f"\n✅ Emails found: {emails}")
    print(f"✅ URLs found: {urls}")
    print(f"✅ Phone Numbers found: {phones}")
    print(f"✅ Credit Card Numbers found: {credit_cards}")
    print(f"✅ Times found: {times}")
    print(f"✅ HTML Tags found: {html_tags}")
    print(f"✅ Hashtags found: {hashtags}")
    print(f"✅ Currency Amounts found: {currency}")
    
    print("\n--- Data Extraction Complete ---")



    if __name__ == "__main__":
        main()