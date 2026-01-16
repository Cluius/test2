from service.address_service import ad_serv
def disp(ad_servi:ad_serv):
    while True:
        print("""Welcome to the taxi service! What do you want to do?
        1. Add an address
        2. Display all addresses
        3. Optimal new taxi stations locator
        4. Exit""")
        option=input()
        if option=="1":
            id=-1
            while id==-1:
                try:
                    id=int(input("What id should the address have?"))
                except:
                    print("invalid id")
                    id=-1
            name=input("What is the name of the address?")
            number = -1
            while number == -1:
                try:
                    number = int(input("What number does the address have?"))
                except:
                    print("invalid number")
                    number = -1
            x = -1
            while x == -1:
                try:
                    x = int(input("What x-coordinate should the address have?"))
                except:
                    print("invalid x")
                    x = -1
            y = -1
            while y == -1:
                try:
                    y = int(input("What y-coordinate should the address have?"))
                except:
                    print("invalid y")
                    y = -1
            ad_servi.add_address(id,name,number,x,y)
        if option=="2":
            ad_servi.display_addr()
        if option=="4":
            break