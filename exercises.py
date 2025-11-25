# Exercise 0
def print_greeting():
    python_is_fun = True
    if python_is_fun:
        print("Python is fun!")

print_greeting()


# Exercise 1
def check_letter():
    letter = input("Enter a letter: ")

    if len(letter) != 1 or not letter.isalpha():
        print("Invalid input. Please enter a single letter.")
        return

    letter_lower = letter.lower()
    vowels = "aeiou"

    if letter_lower in vowels:
        print(f"The letter {letter} is a vowel.")
    else:
        print(f"The letter {letter} is a consonant.")

check_letter()


# Exercise 2
def check_voting_eligibility():
    age_input = input("Please enter your age: ")

  
    try:
        age = int(age_input)
    except ValueError:
        print("Invalid input. Please enter a number.")
        return

    if age < 0:
        print("Age cannot be negative.")
        return

    voting_age = 18

    if age >= voting_age:
        print("You are eligible to vote!")
    else:
        print("You are not old enough to vote.")

check_voting_eligibility()


# Exercise 3
def calculate_dog_years():
    dog_age_input = input("Input a dog's age: ")

    try:
        dog_age = int(dog_age_input)
    except ValueError:
        print("Invalid input. Please enter an integer.")
        return

    if dog_age < 0:
        print("Age cannot be negative.")
        return

    if dog_age <= 2:
        dog_years = dog_age * 10
    else:
        dog_years = 20 + (dog_age - 2) * 7

    print(f"The dog's age in dog years is {dog_years}.")

calculate_dog_years()


# Exercise 4
def weather_advice():
    cold = input("Is it cold? (yes/no): ").lower()
    raining = input("Is it raining? (yes/no): ").lower()

    if cold == "yes" and raining == "yes":
        print("Wear a waterproof coat.")
    elif cold == "yes" and raining == "no":
        print("Wear a warm coat.")
    elif cold == "no" and raining == "yes":
        print("Carry an umbrella.")
    elif cold == "no" and raining == "no":
        print("Wear light clothing.")
    else:
        print("Invalid input. Please answer with yes/no.")

weather_advice()


# Exercise 5
def determine_season():
    month = input("Enter the month of the year (Jan - Dec): ").capitalize()
    day_input = input("Enter the day of the month: ")

    try:
        day = int(day_input)
    except:
        print("Invalid day value.")
        return

    if day < 1 or day > 31:
        print("Day must be between 1 and 31.")
        return


    winter_months = ("Dec", "Jan", "Feb", "Mar")
    spring_months = ("Mar", "Apr", "May", "Jun")
    summer_months = ("Jun", "Jul", "Aug", "Sep")
    fall_months = ("Sep", "Oct", "Nov", "Dec")

    season = ""

    # Winter
    if (month == "Dec" and day >= 21) or month in ("Jan", "Feb") or (month == "Mar" and day <= 19):
        season = "Winter"
    # Spring
    elif (month == "Mar" and day >= 20) or month in ("Apr", "May") or (month == "Jun" and day <= 20):
        season = "Spring"
    # Summer
    elif (month == "Jun" and day >= 21) or month in ("Jul", "Aug") or (month == "Sep" and day <= 21):
        season = "Summer"
    # Fall
    elif (month == "Sep" and day >= 22) or month in ("Oct", "Nov") or (month == "Dec" and day <= 20):
        season = "Fall"
    else:
        season = "Invalid date"

    print(f"{month} {day} is in {season}.")

determine_season()


def guess_number():
    target = 42 

    print("I'm thinking of a number between 1 and 100.")
    print("You have 5 attempts!")

    for attempt in range(1, 6):
        guess_input = input(f"Attempt {attempt}: Enter your guess: ")

        try:
            guess = int(guess_input)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue  

       
        if guess == target:
            print("Congratulations, you guessed correctly!")
            return

      
        if guess < target:
            print("Your guess is too low.")
        elif guess > target:
            print("Your guess is too high.")

        if attempt == 5:
            print("Last chance!")

   
    print("Sorry, you failed to guess the number in five attempts.")

guess_number()
