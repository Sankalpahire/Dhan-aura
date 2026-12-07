

def main_menu(Fin, Report):
    while True:
        print("press 1 to resister a Record")
        print("press 2 to Show records")
        print("press 3 to delete a record")
        print("press 4 to get Reports ")
        print("press 5 to exit")


        try:
            choice = int(input("please enter your choice :"))
            if choice == 1:
                Fin.register_record()
            elif choice == 2:
                Fin.show_records()
            elif choice == 3:
                    pass
            elif choice == 4:
                Report.reports_portal()
            elif choice == 5:
                break
            else:
                print("Invalid choice. Try again.")

        except ValueError:
            print("Please enter a valid number between 1 and 5.")