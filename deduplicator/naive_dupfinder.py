import sys


def dup_finder(filenames :list)-> list[tuple[str, str]]:
    matches = []
    for i_file_a in range(len(filenames)):
        for i_file_b in range(i_file_a):
            if samebytes(filenames[i_file_a], filenames[i_file_b]):
                matches.append((filenames[i_file_a], filenames[i_file_b])) 
    return matches

        

def samebytes(file_a :str, file_b :str) -> bool:

    with open (file_a, "rb") as f:
        file_a_bytes = f.read()
    
    with open(file_b, "rb") as f:
        file_b_bytes = f.read()
    
    return file_a_bytes == file_b_bytes


if __name__ == "__main__":
    print("launching program...")
    duplicates = dup_finder(sys.argv[1:]) 
    for (left, right) in duplicates:
        print(left, right)
