


while 1:
    try:
        i = 0
        int(input("The number of members of the group: "))
        n = int(input("The number of relations: "))
        for i in range(0,n):
            int(input("Relations: "))
        break
    except ValueError as e:
        print(e)