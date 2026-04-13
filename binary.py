def binarysearch(x, A):#:logn
    #TODO:implementera indexering
    """Använd binärsök för att finna x i A som är lista sorterad i stigande ordning. Returnerar (True, index elementet befinner sig på), om elementet existerar
    annars (False, indexet det borde befinna sig på)."""
    if len(A) == 0: #GÖR DETT SNYGGARE SEN, kan nog ändra loopen och skippa några ifsatser
        return (False, 0)
    if len(A) == 1:
        if x == A[0]:
            return (True, 0)
        if x > A[0]:
            return (False, 1)
        else:
            return (False, 0)
    if x < A[0]: #Koll i början för att slippa gå igenom hela listan om man vet att element är för stort eller för litet
        return (False, 0)
    elif x > A[len(A)-1]:
        return (False, len(A))
    index = (len(A)-1)//2
    while len(A) >= 1:
        #INVARIANT: lista är alltid en lista sorterad i stigande ordning, index 
        middle = A[(len(A)-1)//2]
        if x == middle:
            return (True, index)
        if x < middle:
            A = A[0:(len(A)-1)//2]
            index = index - 1 - ((len(A)-1)-(len(A)-1)//2)
        else:
            A = A[(len(A)-1)//2+1:len(A)]
            index = index + 1 + (len(A)-1)//2
    if x > middle:
        return (False, index+1)
    return (False, index)