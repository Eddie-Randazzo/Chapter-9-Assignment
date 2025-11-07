#Pass by value
def increment_value(num):
    num = num + 10 
    print(f"Inside function (after modification): {num}")

actual_param = 5
increment_value(actual_param)
print(f"Outside function (original): {actual_param}") 


#Pass by Reference
def append_item(data_list):
    data_list.append(99)
    print(f"Inside function (after append): {data_list}")

my_list = [1, 2, 3]
append_item(my_list)
print(f"Outside function (original): {my_list}") 
