from pathlib import Path
import os
import shutil


def create_folder():
    folder_name = input("Enter the folder name: ")
    try:
        folder_path = Path(folder_name)
        if not folder_path.exists():
            folder_path.mkdir()
            print("Folder created successfully")
        else:
            print("This folder already exists")
    except Exception as error:
        print(f"Sorry, something went wrong: {error}")

def show_all_items():
    current_path = Path("")
    all_items = list(current_path.rglob('*'))
    for index, item in enumerate(all_items):
        print(f"{index+1} : {item}")

def rename_folder():
    show_all_items()
    old_name = input("Which folder do you want to rename: ")
    old_path = Path(old_name)
    if old_path.exists() and old_path.is_dir():
        new_name = input("Enter the new folder name: ")
        new_path = Path(new_name)
        old_path.rename(new_path)
        print("Folder renamed successfully")
    else:
        print("No such folder found")


def delete_folder():
    show_all_items()
    folder_name = input("Which folder do you want to delete: ")
    folder_path = Path(folder_name)
    if folder_path.exists() and folder_path.is_dir():
        # p.rmdir()   issue: remove when foler is empty instead of it we use shutil.rmtree(path)
        shutil.rmtree(folder_path)
        print("Folder deleted successfully")
    else:
        print("Invalid folder name, please try again")


def create_file():
    file_name = input("Enter the file name: ")
    try:
        file_path = Path(file_name)
        if not file_path.exists():
            with open(file_path, "w") as file_handle:
                content = input("Enter the file content: ")
                file_handle.write(content)
                print("File created successfully")
        else:
            print("This file already exists")
    except Exception as error:
        print(f"Something went wrong: {error}")

def read_file():
    show_all_items()
    try:
        file_name = input("Which file do you want to read: ")
        file_path = Path(file_name)
        if file_path.exists() and file_path.is_file():
            with open(file_path, "r") as file_handle:
                file_handle.read()
        else:
            print("File not found, please check the name")
    except Exception as error:
        print(error)

def update_file():
    print("Press 1 to rename the file")
    print("Press 2 to add content to the file")
    print("Press 3 to overwrite the file content")
    update_choice = int(input("Enter your choice: "))
    if update_choice == 1:
        show_all_items()
        try:
                old_name = input("Which file do you want to rename: ")
                old_path = Path(old_name)
                new_name = input("Enter the new file name: ")
                new_path = Path(new_name)
                if old_path.exists() and old_path.is_file():
                    old_path.rename(new_path)
                    print("File renamed successfully")
                else:
                    print("No such file found")
        except Exception as error:
                print(f"An error occurred: {error}")
    elif update_choice == 2:
        show_all_items()
        file_name = input("Which file do you want to add content to: ")
        try:
                file_path = Path(file_name)
                content = input("Enter the content to add: ")
                if file_path.is_file():
                    with open(file_path, "a") as file_handle:
                        file_handle.write(" ",content)
                else:
                    print("This is not a file")
        except Exception as error:
            print(error)

    elif update_choice == 3:
        show_all_items()
        file_name = input("Which file do you want to overwrite: ")
        try:
                    file_path = Path(file_name)
                    content = input("Enter the new content: ")
                    if file_path.is_file():
                        with open(file_path, "w") as file_handle:
                            file_handle.write(content)
                    else:
                        print("This is not a file")
        except Exception as error:
                    print(error)
        
def delete_file():
    show_all_items()
    file_name = input("Which file do you want to delete: ")
    try:
        file_path = Path(file_name)
        if file_path.exists() and file_path.is_file():
                os.remove(file_path)    # also use p.unlinks()
                print("File deleted successfully")
        else:
                print("No such file found")
    except Exception as error:   
        print(error)

while (True):
       user_choice = int(input("Enter your choice (0 to exit): "))
       if user_choice != 0:
            if user_choice == 1 :
                create_folder()
            if user_choice == 2:
                show_all_items()
            if user_choice == 3:
                rename_folder()
            if user_choice == 4:
                delete_folder()
            if user_choice == 5:
                create_file()
            if user_choice == 6:
                read_file()
            if user_choice == 7:
                update_file()
            if user_choice == 8:
                delete_file()
            continue
       else:
            print("Program closed")
            break
