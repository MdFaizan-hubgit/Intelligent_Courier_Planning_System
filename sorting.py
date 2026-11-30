def merge_sort(parcels):

    if len(parcels)<=1:
        return parcels

    mid=len(parcels)//2

    left=merge_sort(parcels[:mid])
    right=merge_sort(parcels[mid:])

    return merge(left,right)


def merge(left,right):

    result=[]
    i=0
    j=0

    while i<len(left) and j<len(right):

        if (left[i]["priority"],-left[i]["deadline"]) < (right[j]["priority"],-right[j]["deadline"]):
            result.append(right[j])
            j+=1

        else:
            result.append(left[i])
            i+=1

    result.extend(left[i:])
    result.extend(right[j:])

    return result