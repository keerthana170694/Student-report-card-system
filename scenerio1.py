class student:
    def __init__(self,name,subjects):
        self.subjects=subjects
        self.name=name
    def show_mark(self):
        print(f"mark_report: {self.name}:")
        for subject,marks in self.subjects.items():
            print(f" {subject}: {marks}")
        print("_"*30)
ravi=student("Ravi",{"math":78,"science":67,"tamil":87})
ravi.show_mark()
anu=student("anu",{"math": 89, "sci": 67})
anu.show_mark()
