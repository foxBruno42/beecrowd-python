class Solution:
    def show_numbers():
        x = int(input())
        y = int(input())
        count = 1
        soma = x
        while x >= y:
            y = int(input())

        while soma <= y:
            x += 1
            soma += x
            count += 1

        print(count)

if __name__ == "__main__":
    try:
        Solution.show_numbers()
    except ValueError:
        pass

    