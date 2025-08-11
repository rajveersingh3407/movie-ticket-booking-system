global f
f = 0 
def t_movie():
    global f
    f = f+1
    print("which movie do you want to watch?")
    print("1,SITA RAMAM ")
    print("2,JINDAGI NA MILEGI DOBARA ")
    print("3,YEH JAWANI HAI DEEWANI")
    print("4,back")
    movie = int(input("choose your movie: "))
    if movie == 4: 
      center()
      theater()
      return 0
    if f == 1:
      theater() 
def theater():
    print("which screen do you want to watch movie: ")
    print("1,SCREEN 1")
    print("2,SCREEN 2")
    print("3,SCREEN 3")
    a = int(input("choose your screen: "))
    ticket = int(input("number of ticket do you want?: "))
    timing(a) 
def timing(a):
    time1 = {
        "1": "10.00AM-1.00PM",
        "2": "1.10PM-4.10PM",
        "3": "4.20PM-7.20PM",
        "4": "7.30PM-10.30PM"
    }
    time2 = {
        "1": "10.15AM-1.15PM",
        "2": "1.25PM-4.25PM",
        "3": "4.35PM-7.35PM",
        "4": "7.45PM-10.45PM"
    }
    time3 = {
        "1": "10.30AM-1.30PM",
        "2": "1.40PM-4.40PM",
        "3": "4.50PM-7.50PM",
        "4": "8.00PM-10.45PM"
    }
    if a == 1:
        print("choose your time:")
        print(time1)
        t = input("select your time:")
        x = time1[t]
        print("successful!, enjoy movie at "+x)
    elif a == 2:
        print("choose your time:")
        print(time2)
        t = input("select your time:")
        x = time2[t]
        print("successful!, enjoy movie at "+x)
    elif a == 3:
        print("choose your time:")
        print(time3)
        t = input("select your time:")
        x = time3[t]
        print("successful!, enjoy movie at "+x)
    return 0
 
 
def movie(theater):
    if theater == 1:
        t_movie()
    elif theater == 2:
        t_movie()
    elif theater == 3:
        t_movie()
    elif theater == 4:
        city()
    else:
        print("wrong choice")
 
 
def center():
    print("which theater do you wish to see movie? ")
    print("1,BASANT MULTIPLEX")
    print("2,PVR")
    print("3,JCM")
    print("4,back")
    a = int(input("choose your option: "))
    movie(a)
    return 0 
def city():
    print("Hi welcome to movie ticket booking: ")
    print("where you want to watch movie?:")
    print("1,Ambikapur")
    print("2,Raipur ")
    print("3,Bilaspur ")
    place = int(input("choose your option: "))
    if place == 1:
      center()
    elif place == 2:
      center()
    elif place == 3:
      center()
    else:
      print("wrong choice")
city() 
