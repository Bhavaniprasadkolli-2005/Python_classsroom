#    Subset,Superset,disjoint:
# A = {1,2}
# B = {1,2,3,4}
# print(A.issubset(B))
# print(B.issuperset(A))
# print(A.isdisjoint({7,8}))
# print(B.isdisjoint({4,9}))


# Any duplcates:
# nums = [4,8,15,8,23]
# print(len(nums)!=len(set(nums)))    

# common friends
# mines = {"RAvi","Sita","Amit","Kiran"}
# yours = {"Sita","Kiran","Neha"}
# print(sorted(mines & yours))


# Unique words
text = "to be or not to be"
words = set(text.split())
print(len(words))
print(sorted(words))
