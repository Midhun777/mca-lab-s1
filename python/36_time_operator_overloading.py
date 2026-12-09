class Time:
    def __init__(self, hour, minute, second):
        self.__hour = hour
        self.__minute = minute
        self.__second = second

    def __add__(self, other):
        seconds = self.__second + other.__second
        minutes = self.__minute + other.__minute + seconds // 60
        hours = self.__hour + other.__hour + minutes // 60
        return Time(hours, minutes % 60, seconds % 60)

    def display(self):
        print(f"{self.__hour} : {self.__minute} : {self.__second}")


print("Time 1")
h1 = int(input("Enter hour: "))
m1 = int(input("Enter minute: "))
s1 = int(input("Enter second: "))
t1 = Time(h1, m1, s1)

print("\nTime 2")
h2 = int(input("Enter hour: "))
m2 = int(input("Enter minute: "))
s2 = int(input("Enter second: "))
t2 = Time(h2, m2, s2)

total = t1 + t2
print("\nTotal Time:", end=" ")
total.display()
