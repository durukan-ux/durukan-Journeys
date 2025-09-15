name = 'null'
age = 24

print('My name is {} i am {} years old'.format(name, age))       # kwargs ve args degerlerini format icinde  paranteze yerlestiriyoruz
print('My name is {n} i am {a} years old'.format(n=name, a=age)) # parametrelere isim atayarak suslu parantez icinde kullanabiliriz
print('My name is {a} i am {n} years old'.format(n=name, a=age)) # ters veya duz siralamayi istedigimiz gibi yapabiliriz
print('My name is {1} i am {0} years old'.format(name, age))     # index numarasi ile de suslu parantezleri doldurabiliriz

result = 300 / 730

print("The result is {r:1.3}".format(r=result))  # float degerinin virgulden sonraki gosterimini sinirlayabiliriz
