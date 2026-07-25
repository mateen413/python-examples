with open("practice.txt", "r") as f:
      data = f.read()
      new_data = data.replace("java", "python")
      print(new_data)
      with open("practice.txt", "w") as f:
            f.write(new_data)

word = "python"
with open("practice.txt", "r") as f:
      data = f.read()
      if(word in data != -1):
            print("Found")
      else:
            print("Not found")

def check_for_line():
      word = "python"
      data = True
      line_no = 1
      with open("practice.txt", "r") as f:
            while data:
                  data = f.readline()
                  if(word in data):
                        print(line_no)
                        return
                        line_no += 1
                        return -1
check_for_line()