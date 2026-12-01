interface Student {
    void displayStudent();
}

interface Sports {
    void displaySports();
}

class College implements Student, Sports {

    String name;
    int rollNo;
    String sport;

    College(String name, int rollNo, String sport) {
        this.name = name;
        this.rollNo = rollNo;
        this.sport = sport;
    }


    public void displayStudent() {
        System.out.println("Student Name: " + name);
        System.out.println("Roll Number: " + rollNo);
    }

    public void displaySports() {
        System.out.println("Sport: " + sport);
    }
}

public class Practical_16 {
    public static void main(String[] args) {

        College c1 = new College("Ashutosh", 101, "Cricket");

        System.out.println(" College Details ");

        c1.displayStudent();
        c1.displaySports();
    }
}