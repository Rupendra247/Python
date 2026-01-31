
                         # tupil
# empty_tupil = ()
# t = tupil()

# numbers = (1,2,3,4,5)
# fruits = ('apple' ,'banana' ,'orange')

# a = (1,2,3,2,2,2,4,5,'apple','banana',"orange")
# print(len(a))  # this count the length not index that is 8
# print(a.count('apple')) #this count how many apple are there that is 1 
# print(a.count(2))   # 4
# b =a.index('apple')
# print(b)

# t1 =(1,2)
# t2 =(3,4)
# t3 = t1 + t2
# print(t3)

# fruits = ('apple','banana','orange')
# fruits.del('apple')   # error  because tupil is immutable this cannot be changed

# number  = (1,2,3,4,"apple" "banana" )
# print(a.count("apple")) #it count the number of apple output is 1 

# this_tuple = (1) # this is not tuple this is int 

# this_tuple = (1,) # this is tuple

# i,j,k = (1,2,3) # unpacking the tuple
# i = (1,2,3)  # this is packing because it is assigned to single variable


                      #set
# set is not ordered or index 
# set() # empty set is written 

# a ={1,2,3,4,4,5,6,1,1,1,5,6,7,8,8,9,5,6,7,7} # set doesnt repeat 
# print(a)

# set = {
#      1,2,3,4,5,6,7,8,8,8
# }
# print(set)

# thisset = {'apple' ,'banana', 'cherry'} # we should give comma(,) so they take space or than these {'applebananacherry', 'orange'}
# thisset.add("orange")
# print(thisset)

# thisset = {'apple' ,'banana', 'cherry'} 
# thisset.remove("banana")
# print(thisset)                                 #this remove banana form the set 

# thisset = {'apple' ,'banana', 'cherry'} 
# thisset.discard('baaananna')
# print(thisset)                   # this discard doesnot provide any error but remove create error if the items is not in set 

# thisset = {'apple' ,'banana', 'cherry'} 
# tropical = {'pineapple', 'mango' ,'papaya'}
# thisset.update(tropical)
# print(thisset)

                                      #Dictionary
a = {}
b = dict() # empty dect 

person = { "name":'ram',"age" : 20, 'study':"sunway"}  # key and value is count as 1 
print(len(person))
print(person["age"] , person["name"])
print('name' in person)
print(person.get('name'))
print(person.keys())
print(person.values())
print(person.items())
