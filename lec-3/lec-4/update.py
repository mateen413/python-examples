student = {
    "name" : "aliya",
    "id": {
        "marks" : 99,
        "age" : 77,
         "subject": "math"  }
}
print(student.update({"city" : "lahore"}))
print(student)
#uper wala karain ya nichy same cheez hai
new_dict = ({"city" : "lahore","city" : "lahore"})
student.update(new_dict)
print(student)