class Person {
    String name;
    int age;

    void displayPerson() {
        System.out.println("Name: " + name);
        System.out.println("Age: " + age);
    }
}

// Single Inheritance
class Student extends Person {
    int rollNo;

    void displayStudent() {
        displayPerson();
        System.out.println("Roll Number: " + rollNo);
    }
}

// Multilevel Inheritance
class Result extends Student {
    int marks;

    void displayResult() {
        displayStudent();
        System.out.println("Marks: " + marks);
        
    }
}

// Hierarchical Inheritance
class Teacher extends Person {
    int teacherId;

    void displayTeacher() {
        displayPerson();
        System.out.println("Teacher ID: " + teacherId);
    }
}

public class Pract15 {
    public static void main(String[] args) {

        Student s = new Student();
        s.name = "Rahul";
        s.age = 20;
        s.rollNo = 101;

        System.out.println("Student Details:");
        s.displayStudent();

        Result r = new Result();
        r.name = "Aman";
        r.age = 21;
        r.rollNo = 102;
        r.marks = 85;

        System.out.println("\nResult Details:");
        r.displayResult();

        Teacher t = new Teacher();
        t.name = "Mr. Sharma";
        t.age = 40;
        t.teacherId = 501;

        System.out.println("\nTeacher Details:");
        t.displayTeacher();
    }
}