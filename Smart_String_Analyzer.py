from collections import Counter
def get_text():
    text = input("Enter your text: ")
    return text
def count_vowels(text):
    vowels_set = 'aeiouAEIOU'
    count = 0
    for ch in text:
        if ch in vowels_set:
            count += 1
    return count
def count_consonants(text):
    vowels_set1 = "aeiouAEIOU"
    count1 = 0
    for cha in text:
        if cha not in vowels_set1:
            count1 += 1
    return count1
def count_digits(text):
    digits = "1234567890"
    digit_count = 0
    for i in text:
        if i in digits:
            digit_count += 1
    return digit_count
def count_words (text):
    return len(text.split())
def longest_word(text):
    text1=text.split()
    long_word = ""
    for wrd in text1:
        if len(wrd) > len(long_word):
            long_word = wrd
    return long_word
def shortest_word(text):
    text2=text.split()
    short_word = text2[0]
    for wr_d in text2:
        if len(wr_d) < len(short_word):
            short_word = wr_d
    return short_word
def Palindrome_word(text):
    txt1 = text.split()
    rev_txt = txt1[::-1]
    if txt1 == rev_txt:
        return True
def frequency_of_cha(text):
    text = text.lower()
    text = text.replace(" ","")
    return Counter(text)
def display_results(text):
    print("\n----WELCOME TO SMART STRING ANALYZER----")
    print("\n***STRING ANALYSIS REPORT***")
    print("Original Text:",text)
    print("Vowels Count:",count_vowels(text))
    print("Consonants Count:",count_consonants(text))
    print("Digits Count:",count_digits(text))
    print("Words Count:",count_words(text))
    print("Longest word:",longest_word(text))
    print("Shortest_word:",shortest_word(text))
    print("Palindrome :",Palindrome_word(text))
    print("frequency of character:",frequency_of_cha(text))
def main():
    text = get_text()
    display_results(text)
main()






