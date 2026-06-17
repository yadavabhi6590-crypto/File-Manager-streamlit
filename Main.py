
from pathlib import Path
import os


def createfile():
    try:
        name =input("Please tell your file name:-")
        file_Path=Path(name)
        if  not file_Path.exists():
            with open(file_Path,"w")as fs:
                data=input("What you want to write")
                fs.write(data)
            print("File created successfully")
        else:
            print("Error File name already exisist")
    except Exception as err:
        print(f"An Error occured as {err}")

def readfile():
    try:
        name=input("Please tell your file name:-")
        file_path=Path(name)
        if file_path.exists():
            with open(file_path,"r") as fs:
                contenct=fs.read()
                print(f"Your file contect is \n {contenct}")
        else:
            print("Error no such file exists")
    except Exception as err:
        print(f"An Error occured as {err}")

def updatefile():
    try:
        name= input("Please tell your file name:")
        file_path=Path(name)

        if file_path.exists():
            print("Operation")
            print("1.Appending the content")
            print("3.Overwriting the file ")

            choice = int(input("Enter your option:-"))

            if choice == 1:
                newname=input("Tell your new file name:-")
                new_path=file_path(newname)
                if not new_path.exists():
                    file_path.rename(new_path)
                    print("Renamed successfully")
                else:
                    print("file already exists")
            elif choice ==2:
                with open(file_path,"a") as fs:
                    data=input("what do yoe want to append:")
                    fs.write("\n"+data)
                    print("Successfully appended")
            elif choice==3:
                with open(file_path,"w") as fs:
                    data=input("what do you want to overwrite:-")
                    fs.write("\n"+data)
                    print("successfull overwrite")
    except Exception as err:
        print(f"An error occurd as {err} ")
        

def deletefile():
    try:
        name=input("Please tell you file name:-")
        file_path=Path(name)
        if file_path.exists():
            file_path.unlink()
            print("File deleted successfully ")
        else:
            print("Error no such file exists")
    except Exception as err:
        print(f"An error occurd as {err}")


print("Press 1 for creating a file")
print("Press 2 for reading a file")
print("Press 3 for Updating a file")
print("Press 4 for Deleting a file")

a=int(input("\n tell your response:-"))

if a ==1:
    createfile()

if a ==2:
    readfile()

if a ==3:
    updatefile()

if a ==4:
    deletefile()