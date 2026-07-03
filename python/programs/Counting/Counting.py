def countingList(lst, item):
	count = 0
        ind=0
        for it in lst:
                if it == item:
			count = count + 1
                        ind=lst.index(it)
                        print(ind)
	return count
    
	
input_string = input("Enter the list elements separated by space : ")
lst = input_string.split()
item = input("Enter the item to be searched")
countingList(lst,item)
print(item,"occurs",count,"times in the above given index")
