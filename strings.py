name = 'null'
surName = 'Durukan'
age = 24

greetings = 'Hi My name is ' + name + ' ' + surName + ' and \nI am ' + str(age) + ' years old'

print(greetings)            # Tum metni yazdirir
print(greetings[0])         # Ilk karakteri yazdirir
print(len(greetings))       # Metnin uzunlugunu verir
print(greetings[-5])        # Sondan 5. karakteri yazdirir
print(greetings[3:])        # Ilk 3 karakteri atlar, geri kalani yazdirir
print(greetings[:21])       # Bastan 21. karaktere kadar yazdirir
print(greetings[1:18:2])    # 1’den 18’e kadar, 2’ser 2’ser atlayarak yazdirir
