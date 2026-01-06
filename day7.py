# f = open("demo.txt", "r")

# data = f.read()
# print(data)

# line1 = f.readline()
# print(line1)

# line2 = f.readline()
# print(line2)

# line3 = f.readline()    
# print(line3)

# f.close()

# f = open("demo.txt", "a")

# f.writelines("""i am learning python for devops automation
# 1  clear
# 2  apt update -y
# 3  apt install docker.io
# 4  systemctl start docker
# 5  systemctl enable docker
# 6  docker --version
# 7  sudo systemctl status docker
# 8  systemctl status docker
# 9  docker pull nginx
# 10 docker ps
# 12 docker start
# 13 docker ps
# 14 docker images
# 15 docker start ad5708199ec7
# 16 systemctl status docker
# """)

# f.close()

# f = open("check.txt", "w")
# f.close()

# with open("demo.txt", "r") as f:
#     data = f.read()
#     print(data)

# with open("demo.txt", "a+") as f:
#     f.write("""This is a new line added to the file.
# i am learning python for devops automation
# 1  clear
# 2  apt update -y
# 3  apt install docker.io
# 4  systemctl start docker
# 5  systemctl enable docker
# 6  docker --version
# 7  sudo systemctl status docker
# 8  systemctl status docker
# 9  docker pull nginx
# 10 docker ps
# 12 docker start
# 13 docker ps
# 14 docker images
# 15 docker start ad5708199ec7
# 16 systemctl status docker
# """)

 
# import os

# os.remove("tempory.txt")

# with open("lap.txt", "w") as f:
#     f.write("hii everyone\nwe are learning file i/o in python\n")
#     f.write("using java.\ni like programming in java.")

# with open("lap.txt", "r") as f:
#     data = f.read()

# data = data.replace("java", "python")

# with open("lap.txt", "w") as f:
#     f.write(data)

# print(data)

# word = "python"
# with open("lap.txt", "r") as f:
#     data = f.read()
#     if(data.find(word) != -1):
#         print(f"The word '{word}' is found in the file.")
#     else:
#         print(f"The word '{word}' is not found in the file.")

# def check_for_line():
#     word = "python"
#     line_no = 1
#     with open("lap.txt", "r") as f:
#         data = f.readline()
#         while data:
#             if word in data:
#                 print(line_no)
#                 return
#             line_no += 1
#             data = f.readline()
#     return -1

# check_for_line()
count = 0
with open("lap.txt", "r") as f:
    data = f.read()
    print(data)

    nums = data.split(",")
    for val in nums:
        val = val.strip()
        if val.isdigit() and int(val) % 2 == 0:
            count += 1

print(count)
