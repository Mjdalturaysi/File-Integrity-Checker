from integrity import *

old_data = load_database()
new_data = scan_folder("test_files")

compare_files(old_data, new_data)

save_database(new_data)
