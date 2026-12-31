// my name is Srushti
// o/p = My Name Is Srushti

// My nAMe iS SruSHti
// o/p = My Name Is Srushti

import java.util.*;

public class program740
{
    public static void main(String A[])
    {
        Scanner sobj = new Scanner(System.in);
        String str = null;
        
        System.out.println("Enter a String");
        str = sobj.nextLine();

        str = str.trim();

        str = str.replaceAll("\\s+", " ");

        str = str.toLowerCase();

        System.out.println(str);

        
        sobj.close();
    }
}
