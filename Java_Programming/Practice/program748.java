// my name is Srushti
// o/p = ym eman si ithsurS

import java.util.*;

class StringX
{
    public String WordReverse(String str)
    {
        str = str.trim();

        str = str.replaceAll("\\s+", " ");

        String Tokens[] = str.split(" ");

        StringBuffer sb = null;
        StringBuffer FinalStr = new StringBuffer("");

        for(int i = 0 ; i < Tokens.length ; i++)
        {
            sb = new StringBuffer(Tokens[i]);
            sb = sb.reverse();
            FinalStr = FinalStr.append(sb);
            FinalStr = FinalStr.append(" ");
        }

        String Output = new String(FinalStr);

        Output = Output.trim();

        return Output;
    }
}

public class program748
{
    public static void main(String A[])
    {
        Scanner sobj = new Scanner(System.in);
        String str = null;
        
        System.out.println("Enter a String");
        str = sobj.nextLine();
        
        StringX strobj = new StringX();

        String sret = strobj.WordReverse(str);

        System.out.println(sret);
    
        sobj.close();
    }
}
