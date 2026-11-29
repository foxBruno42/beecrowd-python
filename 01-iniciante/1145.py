class Solution:
    def show_numbers():
        show = int(input())
        while show > 0:
            for i in range(1,show+1):
                if(i==show):
                    print(i)
                else:
                    print(f"{i}",end=" ")
            show = int(input())

if __name__ == "__main__":
    try:
        Solution.show_numbers()
    except ValueError:
        pass