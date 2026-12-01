import java.util.Scanner;

public class larp{
    public static void main(String[] args){
        System.out.print("Enter: ");


        Scanner sc = new Scanner(System.in);
        int x = sc.nextInt();
        System.out.println("Lorem Ipsum " + x);

        int i = 0;
        while(i<x){
            System.out.println(x*i + " ");
            i++;
        }
    }
}

