// India is my country I live in India
// bharat is my country i love in bharat

import java.util.*;

public class program750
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

        int iCount = 0;

        for(int i = 0 ; i < Tokens.length ; i++)
        {
            if(Tokens[i].equals("India"))
            {
                iCount++;
            }
        }

        System.out.println("Frequency of word is : "+iCount);
    
        sobj.close();
    }
}
