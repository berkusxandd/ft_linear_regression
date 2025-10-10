def main():
    try:
        with open("thetas", "r") as f:
            t0 = float(f.readline())
            t1 = float(f.readline())
    except FileNotFoundError:
        t0 = 0
        t1 = 0
    except Exception as e:
        print("An error occured, exiting...")
        return
    print("please type the milage that you want to estimate the price for")
    x = input()
    estimate = t0 + t1 * float(x)
    print("Estimated price is: " + str(estimate))

if __name__ == '__main__':
    main()