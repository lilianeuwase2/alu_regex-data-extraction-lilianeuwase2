# Regex data extraction tool

this is a Python-based data extraction tool using Regular Expressions (regex) to identify and extract various data from text.

# project overview
this project is a simple command-line application that demonstration how regex is used. it identifies common data types such as email address,URLs, phone number, hashtags and currency amounts from any given text.

the application allows the user to paste their own text for analysis or use the sample text the showcase the application's functionality.

## features 
1. email extraction , finds email addresses 
2. URL extraction, identifies web URLS including http and https 
3. phone number extraction , find phone numbers with multiple formats such as 123-456-7890
4. hashtag extraction, finds social media hashtags like #example 
5. currency extraction, detects dollar amounts 

## setup
this project requires python 

1. clone the repository 
 git clone https://github.com/lilianeuwase2/alu_regex-data-extraction-lilianeuwase2.git
 
2. change to the directory containing the python file
  cd alu_regex-data-extraction-lilianeuwase2
3. run the script
   python main.py


when you run the script you'll be presented with a menu on different options to choose from whether to paste a text or use a sample text
 
*the core of the application lies in the regular expression patterns defined for each data type. the "re" and "findall" function is used to return a list of all non-overlapping matches in the input string.
here is an example of the regex pattern used 
emails: `r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'` . this pattern looks for a sequence of characters , an "@" symbol and a domain with at least two letters example .com .rw
