text_numper= input ("enter a numpers to get Average (with ,):").split(",")

numpers=[]
for item in text_numper:
    a=int(item)
    numpers.append(a)


def Average(list_of_numpers):
    return sum(list_of_numpers)/ len(list_of_numpers)

print(Average(numpers))