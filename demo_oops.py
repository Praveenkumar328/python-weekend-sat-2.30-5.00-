# Exception handling
a = 10
b = 0
# print("Praveen")
# print(a+b)
# print(a/b)
"""
try:
    #block of code
except Exception as e:
    #show exception
"""
'''
try:
    print(a+b)
    print(a/b)
except Exception as e:
    print(e)
finally:
    print("Finished!")
'''
'''
try:
    #index range out of bound
    l = [10,20,30,40]
    #print(l[8])
    s = 'Praveen'
    print(s[10])
except Exception as e:
    print(e)
'''

# assert
'''
a = 101
assert a == 10
print(a)
'''

# raise
'''
try:
    a = 10
    b = 0
    if b == 0:
        raise ZeroDivisionError("Zero Not divied in base area!!")
    print("Add :",a+b)
    print("Sub :",a-b)
    print("div :",a/b)
except Exception as e:
    print(e)

'''

#oops

"""
#class
class classname:
    #propertise
    1.varible
    2.functions

#object
varible = classname()
"""
'''
class car:
    #set of attributes
    brand = None
    model = None
    color = None
    power = None
    torqe = None
    price = None
    #member functions
    def engine(self):
        print(self.model,"engine start,run,stop..")

c1 = car()
# print(c1.brand)
# print(c1.price)
c1.brand = "TATA"
c1.model = 'Nexon'
c1.color = 'Blue'
c1.power = '120 Bhp'
c1.torqe = '250 Nm'
c1.price = 1700000
print("Brand :",c1.brand)
print("Model :",c1.model)
print("Color :",c1.color)
print("Power ",c1.power)
print("Torqe :",c1.torqe)
print("Price :",c1.price)
c1.engine()

print("********************")
c2 = car()
c2.brand = "Hyundai"
c2.model = 'Creta'
c2.color = 'Black'
c2.power = '140 Bhp'
c2.torqe = '350 Nm'
c2.price = 2000000
print("Brand :",c2.brand)
print("Model :",c2.model)
print("Color :",c2.color)
print("Power ",c2.power)
print("Torqe :",c2.torqe)
print("Price :",c2.price)
c2.engine()
'''

#constructor
"""
class classname:
    def __init__(self):
        #Block of code
"""
class mobile:
    brand = None
    model = None
    color = None
    ram = None
    price = None
    def __init__(self,b,m,c,r,p):
        self.brand = b
        self.model = m
        self.color = c
        self.ram = r
        self.price = p
        print("Brand :", self.brand)
        print("Model :", self.model)
        print("Color :", self.color)
        print("Ram :", self.ram,"GB")
        print("Price :", self.price)
        print("END".center(25,"*"))

# m = mobile('Samsung','S25','White',12,130000)
# m1 = mobile('Oppo','X5','Black',8,80000)



"""
1 class -> no of objects
100 class  -> 100 objects => 1*10 = 1000 ojects 
"""

#Single Level Inheritance
class book:
    def book_name(self):
        print("Book Name : Learn Python with in 30 days")
class author(book):
    def author_name(self):
        print("Author Name : Sankar")

# b = book()
# b.book_name()
# a = author()
# a.author_name()
# a.book_name()


#Multi level inheritance

class battery:
    def power(self):
        print("Electrical Power Source")
class phone(battery):
    def call(self):
        print("Ready to talk..")
class sm(phone):
    def wifi(self):
        print("Explore in Internet..")

m = sm()
# m.wifi()
# m.call()
# m.power()


#Hierachical Inhertance

class Upi:
    def transaction(self):
        print("Transaction Activated")

class Gpay(Upi):
    def gpay_money(self):
        print("Gpay Money Transfer")

class Phonepy(Upi):
    def Phonepy_money(self):
        print("Phonepy Money Transfer")


# g = Gpay()
# g.gpay_money()
# g.transaction()
#
# p = Phonepy()
# p.transaction()
# p.Phonepy_money()

#Multiple Inheritance
class camera:
    def pic(self):
        print("Take Pictures")

class ipad:
    def music(self):
        print("Play Music")

class mobile(camera,ipad):
    def call(self):
        print("Ready talk with others")


m = mobile()
m.call()
m.pic()
m.music()
























