# from typing import Dict
# a: Dict[str,int] = {"Mohammed Saad Shaikh" : 100}
# b: Dict[str,int] = {"Mohammed Ashraf Shaikh" : 90}
# c: Dict[str,int] = {"Fahim Yadgar" : 80}
# d: Dict[str,int] = {"Mohammed Arsalan Ansari" : 30}

# merged = a|b|c|d
# print(merged)

name1 = {"saad" : 271, "arsalan" : 260}
name2 = {"arif" : 200, "zara" : 270}
name3 = {"jatin" : 250, "ahmed - raza" : 280}
name4 = {"ibrahim" : 298, "ashraf" : 290}

mer = name1|name2|name3|name4
print(mer)