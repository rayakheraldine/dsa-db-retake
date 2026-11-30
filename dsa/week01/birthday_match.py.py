# brute force
def birthday_match(students): 
    #data is stored as (name,birthday) in each slot
    n=len(students)
    for j in range(n): #O(n)
        (name1, birthday1)=students[j]
        for i in range(j): #O(j)<=O(n)
            (name2, birthday2)=students[i]
            if birthday1==birthday2:
                return (name1, name2)
    return None

# efficient
def birthday_match_eff(students):
    seen={} #O(1)
    for name, bday in students: #O(n)
        if bday in seen:
            other = seen[bday]  #O(1)
            return (name,other)
        seen[bday]=name         #O(1)
    return None

        



