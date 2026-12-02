package com.gerardosystems.oredenamiento.clase;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class ExternalSorting {

    // Intercalación de dos arreglos ya ordenados en uno solo
    public static int[] intercalation(int[] arr1, int[] arr2) {
        int[] result = new int[arr1.length + arr2.length];
        int i = 0, j = 0, k = 0;
        while (i < arr1.length && j < arr2.length) {
            if (arr1[i] <= arr2[j]) result[k++] = arr1[i++];
            else result[k++] = arr2[j++];
        }
        while (i < arr1.length) result[k++] = arr1[i++];
        while (j < arr2.length) result[k++] = arr2[j++];
        return result;
    }

    // Mezcla Directa
    public static void directMerge(int[] arr) {
        if (arr.length > 1) {
            int mid = arr.length / 2;
            int[] left = new int[mid];
            int[] right = new int[arr.length - mid];

            System.arraycopy(arr, 0, left, 0, mid);
            System.arraycopy(arr, mid, right, 0, arr.length - mid);

            directMerge(left);
            directMerge(right);

            int i = 0, j = 0, k = 0;
            while (i < left.length && j < right.length) {
                if (left[i] < right[j]) arr[k++] = left[i++];
                else arr[k++] = right[j++];
            }
            while (i < left.length) arr[k++] = left[i++];
            while (j < right.length) arr[k++] = right[j++];
        }
    }

    // Mezcla Natural
    public static void naturalMerge(int[] arr) {
        boolean sorted = false;
        while (!sorted) {
            sorted = true;
            List<List<Integer>> runs = new ArrayList<>();
            List<Integer> currentRun = new ArrayList<>();
            currentRun.add(arr[0]);

            for (int i = 1; i < arr.length; i++) {
                if (arr[i] >= arr[i - 1]) {
                    currentRun.add(arr[i]);
                } else {
                    runs.add(currentRun);
                    currentRun = new ArrayList<>();
                    currentRun.add(arr[i]);
                    sorted = false;
                }
            }
            runs.add(currentRun);

            if (!sorted) {
                int idx = 0;
                for (List<Integer> run : runs) {
                    for (int val : run) {
                        arr[idx++] = val;
                    }
                }
                // Ordenar por pares de tramos
                directMerge(arr);
            }
        }
    }
}
