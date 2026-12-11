/*
 * ============================================================================
 * AUTOR / CREATOR: Orlando Dario Olaco Resendiz <orlando.cifrallab@gmail.com>
 * PROYECTO / PROJECT: CIFRAL LAB / PROTOTIPO-MMR (MS 408)
 * FECHA / DATE: 2026-12-11 | LICENCIA: Apache 2.0 | DOI: 10.5281/zenodo.25101737
 * AVISO: Este módulo forma parte de la arquitectura original creada por
 * Orlando Dario Olaco Resendiz (orlando.cifrallab@gmail.com). Conserve este encabezado de autoría en cualquier copia.
 * ============================================================================
 */
package com.voynich.mmr;

import java.util.*;

public class ValidadorZipf {

    /**
     * Realiza una auditoría cuantitativa de frecuencias sobre un lote de palabras
     * y calcula el índice de desviación respecto a la Ley de Zipf ideal.
     */
    
    public static String auditarLoteAndroid(String etiquetaModulo, List<String> palabrasLote) {
        if (palabrasLote == null || palabrasLote.isEmpty()) {
            return "ZIPF (Regla 6): Sin tokens para evaluar.";
        }
        Map<String, Integer> mapaFrecuencias = new HashMap<>();
        for (String p : palabrasLote) {
            String limpia = p.toLowerCase().trim();
            if (!limpia.isEmpty()) {
                mapaFrecuencias.put(limpia, mapaFrecuencias.getOrDefault(limpia, 0) + 1);
            }
        }
        List<Map.Entry<String, Integer>> listaOrdenada = new ArrayList<>(mapaFrecuencias.entrySet());
        listaOrdenada.sort((e1, e2) -> e2.getValue().compareTo(e1.getValue()));

        int freqMaxima = listaOrdenada.get(0).getValue();
        double sumaDesviaciones = 0.0;
        int elementosAEvaluar = Math.min(listaOrdenada.size(), 10);

        for (int i = 0; i < elementosAEvaluar; i++) {
            Map.Entry<String, Integer> entrada = listaOrdenada.get(i);
            int rank = i + 1;
            int freqReal = entrada.getValue();
            double freqIdeal = (double) freqMaxima / rank;
            sumaDesviaciones += Math.abs(freqReal - freqIdeal);
        }

        double desviacionPromedio = sumaDesviaciones / elementosAEvaluar;
        String veredictoBreve = (desviacionPromedio <= 2.5)
                ? "AUTÉNTICO (Lengua Natural Regular)"
                : "ANOMALÍA (Algoritmo Artificial)";

        try {
            HistorialZipf.registrarDesviacion(etiquetaModulo, desviacionPromedio, veredictoBreve);
        } catch (Throwable ignored) {}

        return String.format(Locale.US, "ZIPF (Regla 6): Desv=%.4f | Vocab=%d | %s",
                desviacionPromedio, mapaFrecuencias.size(), veredictoBreve);
    }

    public static void auditarLoteTexto(String etiquetaModulo, List<String> palabrasLote) {
        System.out.println("\n=================================================================================================================");
        System.out.println(" AUDITORÍA ESTADÍSTICA DE FRECUENCIAS: LEY DE ZIPF — MÓDULO: " + etiquetaModulo);
        System.out.println("=================================================================================================================");

        if (palabrasLote.isEmpty()) {
            System.out.println("  [!] Lote vacío. No hay sustrato léxico para tabular frecuencias.");
            return;
        }

        // 1. Contar frecuencias exactas de cada token
        Map<String, Integer> mapaFrecuencias = new HashMap<>();
        for (String p : palabrasLote) {
            String limpia = p.toLowerCase().trim();
            if (!limpia.isEmpty()) {
                mapaFrecuencias.put(limpia, mapaFrecuencias.getOrDefault(limpia, 0) + 1);
            }
        }

        // 2. Ordenar las palabras por frecuencia de mayor a menor (Ranking)
        List<Map.Entry<String, Integer>> listaOrdenada = new ArrayList<>(mapaFrecuencias.entrySet());
        listaOrdenada.sort((e1, e2) -> e2.getValue().compareTo(e1.getValue()));

        // 3. Tabular y contrastar contra la constante ideal de Zipf
        System.out.printf("   %-4s | %-12s | %-10s | %-12s | %s%n", "RANK", "TOKEN EVA", "FREQ REAL", "FREQ IDEAL", "DESVIACIÓN");
        System.out.println("  ---------------------------------------------------------------------------------------------------------------");

        int freqMaxima = listaOrdenada.get(0).getValue();
        double sumaDesviaciones = 0.0;
        int elementosAEvaluar = Math.min(listaOrdenada.size(), 10); // Evaluar el top 10 para control analítico

        for (int i = 0; i < elementosAEvaluar; i++) {
            Map.Entry<String, Integer> entrada = listaOrdenada.get(i);
            int rank = i + 1;
            int freqReal = entrada.getValue();
            // Frecuencia ideal esperada: F(max) / Rank
            double freqIdeal = (double) freqMaxima / rank;
            double desviacion = Math.abs(freqReal - freqIdeal);
            sumaDesviaciones += desviacion;

            System.out.printf("   #%-3d | %-12s | %-10d | %-12.2f | ±%.2f%n", 
                    rank, entrada.getKey(), freqReal, freqIdeal, desviacion);
        }

        // 4. Diagnóstico criptográfico de autenticidad lingüística
        double desviacionPromedio = sumaDesviaciones / elementosAEvaluar;
        System.out.println("  ---------------------------------------------------------------------------------------------------------------");
        System.out.printf("  • Tamaño del vocabulario único evaluado : %d tokens.%n", mapaFrecuencias.size());
        System.out.printf("  • Índice de desviación promedio Zipf    : %.4f%n", desviacionPromedio);
        
        String veredictoBreve = "";
        System.out.print("  • DIAGNÓSTICO FORENSE: ");
        if (desviacionPromedio <= 2.5) {
            veredictoBreve = "AUTÉNTICO (Lengua Natural Regular)";
            System.out.println("AUTÉNTICO. Distribución consistente con el comportamiento de una LENGUA NATURAL REGULAR.");
            System.out.println("                          Estructura ortográfica orgánica. Alta resistencia a hipótesis de fraude aleatorio.");
        } else {
            veredictoBreve = "ANOMALÍA (Algoritmo Artificial)";
            System.out.println("ANOMALÍA. Desviación elevada detectada.");
            System.out.println("                          Consistente con sistemas de generación artificial rígida o tablas de sustitución forzada.");
        }
        
        // INYECCIÓN DE CAPTURA EN EL HISTORIAL COMPARATIVO DE MEMORIA
        HistorialZipf.registrarDesviacion(etiquetaModulo, desviacionPromedio, veredictoBreve);
    
         System.out.println("=================================================================================================================");
    }
}
