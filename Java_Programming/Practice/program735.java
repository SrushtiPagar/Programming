import java.util.*;

public class program735 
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

        for(int i = 0 ; i<Tokens.length ; i++)
        {
            System.out.println(Tokens[i] + " : " + Tokens[i].length());
        }

        sobj.close();
    }
}
