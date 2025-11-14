# list_num=[5, 10, 15, 20, 25]
# list_vide=[]
# first_element=list_num[0]
# last_element=list_num[-1]
# list_vide.append(first_element)
# list_vide.append(last_element)
# print(list_vide)
def first_and_last(a_list):
    if not a_list:
        return []
    else:
        return [a_list[0], a_list[-1]]  
x=[5, 10, 15, 20, 35]
result= first_and_last(x)
print(result)
  