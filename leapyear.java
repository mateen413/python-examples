import java.util.Scanner;
public class leapyear {
    public static void main(String[] args) {
        System.out.println("Enter the year");
        Scanner scan = new Scanner(System.in);
    int year = scan.nextInt();
    if((year % 4 == 0 && year % 100!=0) || (year % 400==0));{
        System.out.println(year+"is a leap year");}
        {System.out.println(year+"is not a leap year");}
        scan.close();
        


    
    }
    
}
