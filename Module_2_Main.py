from Environmentz import Environment
if __name__ == "__main__":
    while True:
        try:
            env = Environment
            print("\n\n(ˆ⌣ˆ) Hello please note!, ❤️  -  Hearts for health, ⚡ -  Ligthing for Energy, 🌸  -  flowers for pollen collected \n")
            print("\n (◉ ͜ʖ ◉) IF YOU TYPE \'0 or any character\' you can turn off the Machine \n")
            number_turns = int(input("Enter number of Turns, for the Machine:"))
            if number_turns == 0 or number_turns > 101:
                break
            else:
                print("\n (ㆆ _ ㆆ) --:--  Error Code")
            env.act(env,number_turns)
            
        except:
            print("\n\n |_(ಠ_ಠ)_|  --Hey, Hey!-- What are doing you, Please Input Number! ")
            continue
