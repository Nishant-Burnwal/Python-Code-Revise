from dataclasses import dataclass

@dataclass
class Student:
    name: str
    age: int
    grades: list

    def avg(self):
        return sum(self.grades)/len(self.grades)

    def _repr__(self):
        return f"Student(name={self.name}, age={self.age}, grades={self.grades})"
    
s = Student("Nishant", 25, [85, 90, 78])
print(s)
print(s.name, s.age, s.grades)
print(f"Average grade: {round(s.avg(), 2)}")
