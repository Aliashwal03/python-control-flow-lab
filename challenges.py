

print('----------------------------ch0----------------------------------------------')
def print_greeting():

    python_is_fun = True
    if python_is_fun:
        print("Python is fun!")


print_greeting()

print('----------------------------ch01---------------------------------------------')



def check_letter():
    vowels="aeiou"
    letter = 'a' 
    if letter.lower() in vowels:
        print(f"The letter {letter} is a vowel.")
    else:
        print(f"The letter {letter} is a consonant.")

check_letter()


print('----------------------------ch2----------------------------------------------')



def check_even_or_odd():
    num = 13
    if(num%2==0):
        print('even')
    else:
        print('odd')


check_even_or_odd()

print('----------------------------ch3----------------------------------------------')

def check_temperature():
    temp_c = 32

    if temp_c < 15:
        print("Cold")
    elif 15 <= temp_c <= 29:
        print("Warm")
    else:
        print("Hot")

check_temperature()



print('----------------------------ch4----------------------------------------------')


def apply_discount():
    amount = 72.500  
    discount_rate = 0.10
    if amount >= 50:
        final_price = amount * (1 - discount_rate)
        print(f"Final price: {final_price:.2f}")
    else:
        print('No discount')


apply_discount()


print('----------------------------ch5----------------------------------------------')

def determine_time_of_day():
    hour = 0
    if(hour>=5 and hour<=11):
        print('Morning')
    elif(hour>=12 and hour<=16):
        print('Afternoon')
    elif(hour>=17 and hour<=20):
        print('evening')
    elif(hour>=21 and hour<=23 or hour>=0 and hour<=4):
        print('Night')
    else:
        print('Invalid timinmg')
    

determine_time_of_day()

print('----------------------------ch6----------------------------------------------')



def check_grade():
    score = 7 
    if(score>=90 and score<=100):
        print('A')
    elif(score>=80 and score<=89):
        print('B')
    elif(score>=70 and score<=79):
        print('C')
    elif(score>=60 and score<=69):
        print('D')
    elif( score<60):
        print('F')
    elif( score<0):
        print('the grade can not be negative')
    else:
        print('Invalid Score')


check_grade()