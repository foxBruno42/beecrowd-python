class Solution:
    def ages():
        total = 0
        total_age = 0
        age_person = int(input())
        while (age_person >= 0):
            total += 1
            total_age += age_person
            age_person = int(input())

        print(f"{(total_age/total):.2f}")

if __name__ == "__main__":
    try:
        Solution.ages()
    except ValueError:
        pass