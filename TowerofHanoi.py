def Tower_Hanoi(n, Pole_A, Pole_B, Pole_C):
    if n==1:
        print("Moving 1st Disk", Pole_A, "to", Pole_C)

    else:
        Tower_Hanoi(n-1, Pole_A, Pole_C, Pole_B)
        print("Moving ",n,"th disk", Pole_A, "to", Pole_C)
        Tower_Hanoi(n-1, Pole_B, Pole_A, Pole_C)

num = int(input("Enter the number of disk: "))
Tower_Hanoi(num,"A", "B", "C")
