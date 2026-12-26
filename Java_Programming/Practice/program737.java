import java.util.*;

public class program737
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

        System.out.println("Number of words : "+Tokens.length);

        int iMax= 0;
        String temp = null;

        for(int i = 0 ; i<Tokens.length ; i++)
        {
            if(Tokens[i].length() >= iMax)
            {
                iMax = Tokens[i].length();
                temp = Tokens[i];
            }
        }

        System.out.println("Largest word is : "+temp+ " Having length : "+iMax);

        sobj.close();
    }
}
