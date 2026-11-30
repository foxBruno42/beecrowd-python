class Solution:
    def fibonacci():
        x = int(input())
        n1 = 0
        n2 = 1
        x -=2
        print(n1,end=" ")
        print(n2,end=" ")
        for i in range(x):
            aux = n1 + n2
            n1 = n2
            n2 = aux
            if(i == x-1):
                print(aux)
            else:
                print(aux, end=" ")

if __name__ == "__main__":
    try:
        Solution.fibonacci()
    except ValueError:
        pass