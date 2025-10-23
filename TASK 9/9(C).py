def open_file(content):
    try:
        file=open(content,'r')
        contents=file.read()
        print("filecontents:")
        print(contents)
        file.close()
    except FileNotFoundError:
        print("Error:File not found")
content=input("Input a file name:")
open_file(content)
