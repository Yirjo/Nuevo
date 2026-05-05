
package com.mycompany.matriz;
import java.util.Random ;
import java.util.Scanner ;
        
public class Matriz {

    public static void main(String[] args) {
        
        int[][] matriz = new int [3][3];
        Random rand    = new Random ();
        Scanner sc     = new Scanner (System.in);
        // llenar las matrices aleatoriamente
        for(int i = 0 ; i < 3 ; i ++){
            for(int j = 0 ; j < 3 ; j ++){
                matriz[i][j] = randnex.Int(99)+1 ;    
            }  
        }
         // imprimir la matriz completa----
         System.out.println ("=================");
         System.out.println ("===MATRIZ 3X3====");
         System.out.println ("=================");
          for(int i = 0 ; i < 3 ; i ++){
              System.out.println ("fila" + (i + 1) + ": ");
              for(int j = 0 ; j < 3 ; j ++){
              System.out.printf ("4%d",  matriz[i][j]);
              
              
          }
              
          }
            
}
}
