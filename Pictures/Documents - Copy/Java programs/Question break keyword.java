import java.util.*;
public class JavaBasic {
    public static void main (String args[]) {
        do { 
            System.out.println("enter your number : ");
            Scanner sc = new Scanner (System.in);
            int n = sc.nextInt();

            if(n % 10==0) {
                break;
            }
            System.out.println(n);
        }while (true);
    }
}
