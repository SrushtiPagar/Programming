// my name is Srushti
// o/p = ym eman si ithsurS

import java.util.*;

public class program745
{
    public static void main(String A[])
    {
        Scanner sobj = new Scanner(System.in);
        String str = null;
        
        System.out.println("Enter a String");
        str = sobj.nextLine();
        
        str = str.trim();

        str = str.replaceAll("\\s+", " ");

        String Tokens[] = str.split(" ");

        StringBuffer sb = null;

        for(int i = 0 ; i < Tokens.length ; i++)
        {
            sb = new StringBuffer(Tokens[i]);
            System.out.println(sb.reverse());
        }
    
        sobj.close();
    }
}
