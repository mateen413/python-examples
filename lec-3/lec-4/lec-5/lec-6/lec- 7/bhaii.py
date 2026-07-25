f = open(r"D:\new\demo.txt","r")
data =  f.read()
print(data)
f.close()

f = open("demo.txt", "w")
f.write("Hello Mateen")
f.close()