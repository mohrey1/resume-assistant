from fs_tools import read_file, list_files, write_file, search_in_file

# Test write_file
result = write_file('resumes/test.txt', 'Hello, this is a test resume with Python experience.')
print('write_file:', result)

# Test list_files
result = list_files('resumes')
print('list_files:', result)

# Test read_file
result = read_file('resumes/test.txt')
print('read_file:', result)

# Test search_in_file
result = search_in_file('resumes/test.txt', 'Python')
print('search_in_file:', result)
