import time


def boil_water():
    print("Boiling water...")
    time.sleep(10)
    print("Water boiled!\n")


def chop_veggies():
    print("Chopping veggies...")
    time.sleep(5)
    print("Veggies chopped!\n")


def heat_sauce():
    print("Heating sauce...")
    time.sleep(3)
    print("Sauce heated!\n")


def main():
    print("\n==============================\nStarting salad preparation...\n==============================\n")
    start = time.time()
    boil_water()
    chop_veggies()
    heat_sauce()
    end = time.time()
    print("Salad is ready!\n==============================\n")
    print(f"Total time taken: {end - start:.2f} seconds\n")


main()
