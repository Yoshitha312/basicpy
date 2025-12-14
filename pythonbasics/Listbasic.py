fruits=["apple","banana"]
print(fruits)

#list methods

#1-append(item)

fruits.append("Grapes")
print(fruits)
##['apple', 'banana', 'Grapes']

#2-insert(index,item)

fruits.insert(2,"Fig")
print(fruits)
##['apple', 'banana', 'Fig', 'Grapes']

#3-extend(iterable)
fruits.extend(["kiwi","pear"])
print(fruits)
##['apple', 'banana', 'Fig', 'Grapes', 'kiwi', 'pear']

#4-remove(item) remove specific item
fruits.remove("apple")
print(fruits)
##['banana', 'Fig', 'Grapes', 'kiwi', 'pear']

#5-pop(index=-1) remove from last
fruits.pop()       # Removes last
print(fruits)
##['banana', 'Fig', 'Grapes', 'kiwi']
fruits.pop(0)        # Removes first
print(fruits)
##['Fig', 'Grapes', 'kiwi']

#6-Sort(reverse=False)
numbers = [3, 1, 4]
numbers.sort()               # Ascending by default
print(numbers)
##[1, 3, 4]
numbers.sort(reverse=True)   # Descending
print(numbers)
##[4, 3, 1]

#7-clear()-remove all elements from list
numbers.clear()
print(numbers)
##[]

#8-reverse() reverse list in place
fruits.reverse()
print(fruits)
#['kiwi', 'Grapes', 'Fig']

#9-index(item) index of the first occurrence of item.
print(fruits.index("Fig"))
##2

#10-count(item) number of times item appears.
fruits.append("Fig")
print(fruits.count("Fig"))
##2

#11-copy() shallow copy of the list.

new_list = fruits.copy()
print(new_list)
##['kiwi', 'Grapes', 'Fig', 'Fig']


#12-slicing-list[start:stop:step]
nums = [0, 1, 2, 3, 4, 5, 6]
print(nums[1:5])     # Output: [1, 2, 3, 4]
print(nums[:4])      # Output: [0, 1, 2, 3]
print(nums[3:])      # Output: [3, 4, 5, 6]
print(nums[::2])     # Output: [0, 2, 4, 6] (every second element)
print(nums[::-1])    # Output: [6, 5, 4, 3, 2, 1, 0] (reversed list)

#update
fruits[1] = "mango"
print(fruits)
##['kiwi', 'mango', 'Fig', 'Fig']
