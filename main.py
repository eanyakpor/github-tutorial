


def main():
    print("Hello we will divide two integers")
    num1 = input("Please enter an integer")
    num2 = input("Please enter another integer")
    print(f"loading. . . diving {num1} with {num2}")
    if int(num2) == 0:
        print(f"that is not allowed num2 should not be {num2}")
        return
    return int(num1) / int(num2)
if __name__ == "__main__":
     print('result',main())
