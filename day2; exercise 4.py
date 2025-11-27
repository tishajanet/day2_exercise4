#asking the user for a number and print the square and cube
import sys
def main():
    a = int(input("Enter a number: ")) #let a be 2 as the test value
    square = a * a
    print(f"Square:{square}") #output is 4
    cube = a * a * a
    print(f"Cube:{cube}") #output is 8

    return 0
if __name__ == '__main__':
    sys.exit(main())