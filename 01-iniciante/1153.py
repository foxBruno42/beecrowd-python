class Solution:
    def fatorial():
        x = int(input())
        fact = 1
        for i in range(x):
            fact *= (x-i)

        print(fact) 

if __name__ == "__main__":
    try:
        Solution.fatorial()
    except ValueError:
        pass