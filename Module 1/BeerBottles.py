def countdown(bottles):
    while bottles > 0:
        if bottles == 1:
            bottle_word = "bottle"
        else:
            bottle_word = "bottles"

        print(
            f"{bottles} {bottle_word} of beer on the wall, "
            f"{bottles} {bottle_word} of beer."
        )
        print(
            f"Take one down and pass it around, "
            f"{bottles - 1} bottle(s) of beer on the wall."
        )
        print()
        bottles -= 1


def main():
    bottles = int(input("Enter number of bottles:"))
    countdown(bottles)
    print("Time to buy more bottles of beer.")


if __name__ == "__main__":
    main()
