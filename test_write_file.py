from functions.write_file import write_file

print("Testcase 1")
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))

print("Testcase 2")
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))

print("Testcase 3")
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))

