package Marvellous;

import java.util.*;

public class Matrix
{
    public int Arr[][];
    public int iRow;
    public int iCol;

    public Matrix(int iRow , int iCol)
    {
        System.out.println("Inside constructor");
        this.iRow = iRow;
        this.iCol = iCol;
        Arr = new int[iRow][iCol];
    }

    public void Accept()
    {
        Scanner sobj = new Scanner(System.in);

         System.out.println("Enter the Elements of matrix");

        for(int i = 0 ; i<iRow ; i++)
        {
            for(int j = 0 ; j < iCol ; j++)
            {
                Arr[i][j] = sobj.nextInt();
            }
        }
        sobj.close();
    }

    public void Display()
    {
        System.out.println("Elements of matrix are : ");

        for(int i = 0 ; i<iRow ; i++)
        {
            for(int j = 0 ; j < iCol ; j++)
            {
                System.out.print(Arr[i][j]+"\t");
            }
            System.out.println();
        }
    }
}