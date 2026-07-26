print("HOURS & SECONDS CONVERTER")

def get_data():
    while True:
        method = input("How would you like to convert? Hours to seconds (1), seconds to hours (2) (TYPE THE NUMBER!!!) ")
        if int(method) == 1:
            time = float(input("How many hours? "))
            converted_time = time * 3600
            print(str(time) + " hours is equal to " + str(converted_time) + " seconds.")
        elif int(method) == 2:
            time = float(input("How many seconds? "))
            converted_time = time / 3600
            print(str(time) + " seconds is equal to " + str(converted_time) + " hours.")
        else:
            print("Invalid conversion method")
        next_action = input("Y/N would you like to convert again? ").upper()
        if next_action == "Y":
            print("alright")
        elif next_action == "N":
            print("Ok cya twin")
            break
        else:
            print("uhh I'm gonna take that as you would like to convert again")

get_data()