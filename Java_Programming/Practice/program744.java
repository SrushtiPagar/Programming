// my name is Srushti
// o/p = My Name Is Srushti

// My nAMe iS SruSHti
// o/p = My Name Is Srushti

import java.util.*;

public class program744
{
    public static void main(String A[])
    {
        Scanner sobj = new Scanner(System.in);
        String str = null;
        
        System.out.println("Enter a String");
        str = sobj.nextLine();
        
        StringBuffer sb = new StringBuffer(str);

        System.out.println(sb.reverse());
    
        sobj.close();
    }
}
