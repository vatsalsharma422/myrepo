from rps_game import play_rps
def main():
    while True:
        print("\n ====== STONE,PAPER,SCISSORS=====")
        print("\n=====MENU=====")
        print("1.Play Game")
        print("2.Exit")
        choice = input("Enter your choice:")
        if choice == "1":
            play_rps()
        elif choice == "2":
            print("Goodbye")
            break
        else:
            print("Invalid choice!")
main()
        