def frequency():
    sentence = input("Enter a sentence: ")
    frequency_dict = {}
    for ch in sentence:
        if ch!="":
           if ch in frequency_dict:
             frequency_dict[ch] += 1
           else:
             frequency_dict[ch] = 1
    return frequency_dict
def main():
    freq_dict = frequency(input())
    print(freq_dict)
main()