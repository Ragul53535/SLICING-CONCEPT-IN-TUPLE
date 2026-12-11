#GET A TUPLE DATA USING SLICING

numbers =  (10,20,30,40,50,60,70,80,90,100)
print(numbers[2:5]) #(30,40,50)

fruits = ("apple","mango","pineapple","banana","grapes")
print(fruits[3]) #banana

name = ("ragul","vignesh","kishore","venkatesh","zainul","madhubalan","ram kumar")
print(name[-1:-6:-1]) #("ram kumar","madhubalan","zainul","venkatesh","kishore")

print(name[0::]) #("ragul","vignesh","kishore","venkatesh","zainul","madhubalan","ram kumar")

print(name[0::2]) #("ragul","kishore","zainul","ram kumar")

print(name[-2::-1]) #("madhubalan","zainul","venkatesh","kishore","vignesh","ragul")

print(name[-7:-4]) #("ragul","vignesh","kishore")

print(name[1:7:2]) #("vignesh","venkatesh","madhubalan")

print(name[6:0:-1]) #("ram kumar","madhubalan","zainul","venkatesh","kishore","vignesh")

print(name[:-1]) #("ragul","vignesh","kishore","venkatesh","zainul","madhubalan")

print(name[:4]) #("ragul","vignesh","kishore","venkatesh")

print(name[-3:]) #("zainul","madhubalan","ram kumar")

print(name[::-1]) #("ram kumar","madhubalan","zainul","venkatesh","kishore","vignesh","ragul")