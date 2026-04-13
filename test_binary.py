import unittest
import random
from invariant import binarysearch



#TODO: docstrings, tester på listor där närliggande element inte skiljer på samma värde, 


class TestBinarySearch(unittest.TestCase):
    def test_empty(self):
        """Om listan är tom ska False alltid returneras"""
        A = []
        self.assertEqual(binarysearch(random.randint(0, 10**3), A), (False, 0))

    def test_sizeone(self):
        """Om storleken är ett ska True bara returneras om elementet som sökes är det enda elementet i listan"""
        A = [1]
        self.assertEqual(binarysearch(random.randint(2, 10**3), A), (False, 1))
        self.assertEqual(binarysearch(1, A), (True, 0))

    def test_larger(self):
        size = 100
        A = []
        for i in range(0, size):
            A.append(i)
            self.assertEqual(binarysearch(i, A)[0], True)
            self.assertEqual(binarysearch(i+1, A)[0], False)
            for k in range(0, i+1):
                self.assertEqual(binarysearch(k, A)[0], True)
                self.assertEqual(binarysearch(i+k+1, A)[0], False)
                self.assertEqual(binarysearch(-k-1, A)[0], False)
        for i in range(0, size):
            self.assertEqual(binarysearch(i, A)[0], True)

    def test_randomsteps(self):
        """Testar om binärsök fungerar för lista med randomiserade avstånd mellan närliggande element"""
        size = 10**4
        step_size = 10
        current = 0
        A = []
        for i in range(0, size):
            step = random.randint(1, step_size + 1)
            current += step
            A.append(current)
        for a in A:
            self.assertEqual(binarysearch(a, A)[0], True)

    def test_largerindex(self):
        size = 100
        A = []
        for i in range(0, size):
            A.append(i)
            for k in range(0, i+1):
                self.assertEqual(binarysearch(k, A), (True, k))
                self.assertEqual(binarysearch(i+k+1, A), (False, len(A))) #För stor
                self.assertEqual(binarysearch(-k-1, A), (False, 0)) #För liten
                self.assertEqual((binarysearch(k + 0.5, A)), (False, k+1))
        for i in range(0, size):
            self.assertEqual(binarysearch(i, A)[0], True)

    #Inte relevant för vår uppgift?
    def test_duplicates(self):
        """Om vi har en lista innehållandes flera kopior av samma element, vilket borde då returneras?"""
        pass
unittest.main()