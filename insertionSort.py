
def insertionSort(items):

    for index in range(1, len(items)):

        current = items[index]
        index2 = index

        while (index2 > 0) and (items[index2-1] > current):
            items[index2] = items[index2-1]
            index2 = index2 - 1
        
        items[index2] = current

    return items

items = [59, 63, 33, 10, 40]
print(insertionSort(items))
        
