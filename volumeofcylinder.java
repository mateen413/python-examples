import java.util.Scanner;

public class volumeofcylinder{
public static void main(String[] args){
    final double pi = 3.1415;
    Scanner input = new Scanner(System.in) ;
    System.out.println("Enter radius");
    double radius = input.nextDouble();
    System.out.println("Enter lenght");
    double lenght = input.nextDouble();
    double area = pi*radius*pi;
    double volume = area*lenght;
    System.out.println("Volume of cylinder"= volume);
}
}

