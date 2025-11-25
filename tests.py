from functions.run_python_file import run_python_file
from functions.write_file_content import write_file
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content


def test():
    # result = get_files_info("calculator", ".")
    # print("Result for current directory:")
    # print(result)
    # print("")

    # result = get_files_info("calculator", "pkg")
    # print("Result for 'pkg' directory:")
    # print(result)

    # result = get_files_info("calculator", "/bin")
    # print("Result for '/bin' directory:")
    # print(result)

    # result = get_files_info("calculator", "../")
    # print("Result for '../' directory:")
    # print(result)
    
    # result = get_file_content("calculator", "main.py")
    # print("Result for 'main.py':")
    # print(result)
    
    # result = get_file_content("calculator", "lorem.txt")
    # print("Result for 'lorem.txt':")
    # print(result)

#testing get_file_content
    # result = get_file_content("calculator", "main.py")
    # print("Result for 'main.py':")
    # print(result)
    
    # result = get_file_content("calculator", "pkg/calculator.py")
    # print("Result for 'pkg/calculator.py':")
    # print(result)
    
    # result = get_file_content("calculator", "/bin/cat") #this should return an error string
    # print("Result for '/bin/cat':")
    # print(result)

    # result = get_file_content("calculator", "pkg/does_not_exist.py") #this should return an error string
    # print("Result for 'pkg/does_not_exist.py':")
    # print(result)

#testing write_file my
    # result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    # print("Result for 'lorem.txt':")
    # print(result)

    # result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    # print("Result for 'pkg/morelorem.txt':")
    # print(result)

    # result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    # print("Result for '/tmp/temp.txt':")
    # print(result)

#testing write_file_content
    # result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    # print(result)

    # result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    # print(result)

    # result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    # print(result)

#run python file
    test = run_python_file("calculator", "main.py") #(should print the calculator's usage instructions)
    print(test)
    
    test = run_python_file("calculator", "main.py", ["3 + 5"]) #(should run the calculator... which gives a kinda nasty rendered result)
    print(test)

    test = run_python_file("calculator", "tests.py")
    print(test)
    
    test = run_python_file("calculator", "../main.py") #(this should return an error)
    print(test)

    test = run_python_file("calculator", "nonexistent.py") #(this should return an error)
    print(test)

    test = run_python_file("calculator", "lorem.txt") #(this should return an error)
    print(test)



if __name__ == "__main__":
    test()
