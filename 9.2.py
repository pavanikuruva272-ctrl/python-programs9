file_path="output.txt"
with open(file_path,"w")as file:
    file.write("hello,world!\n")
    file.write("this is a sampletext:")
    print("content witten to",file_path)
