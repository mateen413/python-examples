import java.util.Scanner;
public class number {
  public static void main(String[] args){
    Scanner scan = new Scanner(System.in);
    System.out.println("Enter first number");
    int num1 = scan.nextInt();
    System.out.println("Enter second number");
    int num2 = scan.nextInt();
    System.out.println("Enter third number");
    int num3 = scan.nextInt();

    if (num1<num2 && num2<num3){
        System.out.println("smaller is the "+num1);
    }
    else
    if (num2<num3 && num2<num1){
        System.out.println("smaller is the "+num2);
    }
    else {
        System.out.println("smallest is the "+num3);
    }

       scan.close();
}
    
}
    
  


    

