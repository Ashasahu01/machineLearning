def countingList(lst, item):
	count = 0
	for it in lst:
		if it == item:
			count += 1
	return count

def occurenceIndex(lst,item):
    i=0
    while i < len(lst):
        if lst[i]==item:
            print("Item",item,"occurs at index",i)
        i+=1
    
input_string = input("Enter the list elements separated by space : ")
lst = input_string.split()
item = input("Enter the item to be searched : ")
print("The item ",item,"occurs", countingList(lst, item), "times in the list")
occurenceIndex(lst,item)
