// my name is Srushti
// o/p = My Name Is Srushti

// My nAMe iS SruSHti
// o/p = My Name Is Srushti

import java.util.*;

public class program741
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

        char Arr[] = str.toCharArray();

        for(int i = 0 ; i < Arr.length;i++)
        {
            System.out.println(Arr[i]);
        }
    
        sobj.close();
    }
}
