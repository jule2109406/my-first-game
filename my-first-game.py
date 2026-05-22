import random
#Der Computer denkt sich eine geheime Zahl zwischen 1 und 10 aus
geheimnis = random.randint(1, 10)
print("Willkommwn beim Zahlen-Ratespiel von Jule!")
print("Ich habe mir eine Zahl zwischen 1 und 10 ausgedacht.")
#Hier darfst du deine Zahl eintippen
tipp = int(input("Welche Zahl ist es? Rate mal: "))
if tipp == geheimnis:
    print("Wahnsinn! Du hast meine Zahl erraten! ")
else:
    print("Schade! Die richtige Zahl war {geheimnis}. Versuch es einfach noch einmal.")