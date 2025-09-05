from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

'''
print("Result for current directory:")
print(get_files_info("calculator", "."))

print("Result for 'pkg' directory:")
print(get_files_info("calculator", "pkg"))

print("Result for '/bin' directory:")
print(get_files_info("calculator", "/bin"))

print("Result for '../' directory:")
print(get_files_info("calculator", "../"))
'''

'''
print("Result for lorem file:")
print(get_file_content("calculator", "lorem.txt"))
'''

'''
print("Result for main file:")
print(get_file_content("calculator", "main.py"))

print("Result for pkg/calculator file:")
print(get_file_content("calculator", "pkg/calculator.py"))

print("Result for /bin/cat file:")
print(get_file_content("calculator", "/bin/cat"))

print("Result for pkg/does_not_exist.py file:")
print(get_file_content("calculator", "pkg/does_not_exist.py"))
'''

'''
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
'''

print("Running calculator raw.")
print(run_python_file("calculator", "main.py"))

print("Running calculator with arguments.")
print(run_python_file("calculator", "main.py", ["3 + 5"]))

print("Running recursively.")
print(run_python_file("calculator", "tests.py"))

print("Running outside of allowed area")
print(run_python_file("calculator", "../main.py"))

print("Running nonexistent file.")
print(run_python_file("calculator", "nonexistent.py"))