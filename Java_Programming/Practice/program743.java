// my name is Srushti
// o/p = My Name Is Srushti

// My nAMe iS SruSHti
// o/p = My Name Is Srushti

import java.util.*;

public class program743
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

        char Arr[] = str.toCharArray();

        if(Arr[0] >= 'a' && Arr[0] <= 'z')
        {
            Arr[0] = (char)(Arr[0] - 32);
        }

        for(int i = 0 ; i < Arr.length;i++)
        {
            if(Arr[i] == ' ')
            {
                if(Arr[i+1] >= 'a' && Arr[i+1] <= 'z')
                {
                    Arr[i+1] = (char)(Arr[i+1] - 32);
                }
            }
        }

        String Output = new String(Arr);

        System.out.println("Updated string is : "+Output);
    
        sobj.close();
    }
}
