def dec_to_base(num,base):  
    base_num = "" #create an empty string 
    while num > 0:
        dig = int(num%base)
        if dig < 10:
            base_num = base_num + str(dig)
        else:
            base_num = base_num + chr(ord('A')+dig-10)  #used for value greater than 10
            #ord() converts char into corresponding ASCII774 value
        num = num // base
    base_num = base_num[::-1]  #To reverse the string
    return base_num
	
print(dec_to_base(1,2))
print(dec_to_base(23,2))
print(dec_to_base(10,2))
print(dec_to_base(17,2))
print(dec_to_base(23784,2))
print(dec_to_base(1983,2))
print(dec_to_base(8,2))