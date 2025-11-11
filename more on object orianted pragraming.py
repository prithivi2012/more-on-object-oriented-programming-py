class IOString():
    def __init__(self):
        self.str1=""
    def get_string(self):
        self.str1 = input("enter string: ")
    def print_string(self):
        print("Result is: ",self.str1.upper())
str=IOString()
str.get_string()
str.print_string()


class Employe:
    def __init__(self):
        print("Employe created")
    def __del__(self):
        print("Destroctor created")
def creat_object():
    print("Making object")
    obj=Employe()
    print("Function ended")
    return obj
print("calling creat_object() Function...")
obj=creat_object()
print("program end")


class pair_elements:
    def twoSum(self, nums, target):
        lookup = {}
        for i, num in enumerate(nums):
            if target - num in lookup:
                return (lookup[target - num], i)
            lookup[num] = i
            return None
value = int(input("Enter sum for which you want to make this search : "))
result = pair_elements().twoSum((10,20,30,40,50,60,70), value)
if result:
    print("index1=%d, index2=%d" % result)
else:
    print("No elements add up to the given sum")
