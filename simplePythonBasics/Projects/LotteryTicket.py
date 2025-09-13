import random
import pandas as pd

# tickets = [100,200,300,400,500,600,700,800,900,1000]

ticket_excel = pd.read_excel(r'tickets.xlsx')
print(ticket_excel)
tickets_temp = ticket_excel[['ticket_id']]
print(tickets_temp)
tickets = list(tickets_temp['ticket_id'])
print(tickets)

for x in range(1, 4):

    random.shuffle(tickets)
    # print(tickets)

    my_choice = random.choice(tickets)
    print(my_choice)

    if x == 1:
        print("congrats : ", my_choice, " is the first prize winner")
    elif x == 2:
        print("congrats : ", my_choice, " is the second prize winner")
    elif x == 3:
        print("congrats : ", my_choice, " is the third prize winner")

    tickets.remove(my_choice)
    print(tickets)
    print("\n ========================================= \n")
