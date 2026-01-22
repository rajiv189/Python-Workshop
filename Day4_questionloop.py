


'''def main():
    days_of_week = ("Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday")

    while True:
        user_input = input("Enter a number (1-7) to get the day of the week, or 'exit' to quit: ")
        
        if user_input.lower() == 'exit':
            print("Exiting the program.")
            break
        
        try:
            number = int(user_input)
            if 1 <= number <= 7:
                print(days_of_week[number - 1])
            else:
                print("Invalid input. Please enter a number between 1 and 7.")
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 7, or 'exit' to quit.")

if __name__ == "__main__":
    main()'''



val='proceed'
days=("Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday")
while val !='exit':
    val=input('Enter 1 to 7,exit for EXIT: ')
    try:
        val=int(val)
        print(days[val-1]) if val<=7 else print('number between 1 to 7 plz')
    except:
        continue
