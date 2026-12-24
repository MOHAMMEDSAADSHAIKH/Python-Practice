# from typing import List,Tuple,Union,Dict

# numbers : List[int] = [1,2,3,4,5,6]

# persons: Tuple[str,int] = ["Mohammed Saad Shaikh",123]

# cars: Dict[str,int] = {"BMW" : 1,"Ferrari" : 3}

# identfier: Union[int,str] = 123,"Saad"
# identifier  = 12345

# print(numbers)
# print(persons)
# print(cars)
# print(identifier)

from typing import List,Tuple,Dict,Union

numbers: List[int] = [1,2,3,4,5]

persons: Tuple[str] = ["Saad","Arsalan","Ashraf","Ibrahim"]

marks: Dict[str,int] = {"Mohammed Saad Shaikh" : 100,"Ashraf" : 99, "Arsalan" : 90}

identifier: Union[str,int] = "Saad",3214

print(numbers)
print(persons)
print(marks)
print(identifier)