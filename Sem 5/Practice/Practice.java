import java.util.Scanner;

public class Practice{
    public static void main(String[] args){
        P1_P2 p1 = new P1_P2();
        // p1.work();
        P3 p3 = new P3();
        // p3.work();

        P11 p11 = new P11();
        p11.work();


    }
}

class P1_P2{
    //Primitive DataTypes
    int i =10;
    short s = 10;
    float f = 10.0f;
    long l = 10000L;
    double d = 120.00;
    boolean b = true;
    byte by = 1;
    char c = 'a';

    //Non Primitive
    String st = "Hello";
    String[] Arr = {"One", "Two","Three","Four"};


    void work(){

        for(String j  : Arr){
            System.out.println(j);
        }
        
    }
}

class P3{
    //Widening and narrowing 
    int a = 10;
    double newa = a;
    double b = 99.99;
    int newb = (int)b;

    void work(){
        System.out.println(newa + "  " + newb);
    }
}

class P4{
    //Operators
    int a=10,b=20;

    void work(){
        System.out.println(a+b);
        System.out.println(a-b);
        System.out.println(a*b);
        System.out.println(a/b);
        System.out.println(a%b);
        System.out.println(a==b);
        System.out.println(a!=b);
        System.out.println(a>=b);
        System.out.println(a<=b);
        System.out.println(a<b);
        System.out.println(a>b);
        System.out.println(a & b);
        System.out.println(a | b);
        System.out.println(a ^ b);

    }
}

class P5{
    void work(){
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt();
        int b = sc.nextInt();

        int sum = a+b;
        System.out.println(sum);
        sc.close();
    }

}

class P6{
    void work(){
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt();

        switch(a){
        case 1 : System.out.println("January"); break;
        case 2 : System.out.println("January"); break;
        case 3 : System.out.println("January"); break;
        case 4 : System.out.println("January"); break;
        case 5 : System.out.println("January"); break;
        case 6 : System.out.println("January"); break;
        case 7 : System.out.println("January"); break;
        case 8 : System.out.println("January"); break;
        case 9 : System.out.println("January"); break;
        case 10 : System.out.println("January"); break;
        case 11 : System.out.println("January"); break;
        case 12 : System.out.println("January"); break;
        default : System.out.println("Error");
        }
        sc.close();
    }
    
}

class P8{
    void work(){
        for(int i = 1; i <16; i++){
            if(i == 5){continue;}
             
            if(i==12){break;}
            System.out.print(i + " ");
            
        }
    }
}

class P9{
    void work(){
        String key = "java123";
        Scanner sc = new Scanner(System.in);
        String input = "";

        while(!input.equals(key)){
            input = sc.nextLine();
        }

    }
}


class Student{
    String name;
    int marks;

    Student(String name, int marks){
        name = name;
        marks = marks;
    }
}
class P10{
    void work(){
        Student s1 = new Student("A",60);
        Student s2 = new Student("B",90);
        Student s3 = new Student("C",80);

        Student top = s1;
        if(s2.marks>top.marks){top = s2;}
        if(s3.marks>s2.marks){top = s3;}

        System.out.println(top.name+" "+top.marks);

        
    }
}

class P11{
    void work(){
        Student s1 = new Student("A",60);
        System.out.println(s1.name+ ' '+ s1.marks);
    }
    
}