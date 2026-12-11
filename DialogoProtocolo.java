/*
 * ============================================================================
 * AUTOR / CREATOR: Orlando Dario Olaco Resendiz <orlando.cifrallab@gmail.com>
 * PROYECTO / PROJECT: CIFRAL LAB / PROTOTIPO-MMR (MS 408)
 * FECHA / DATE: 2026-12-11 | LICENCIA: Apache 2.0 | DOI: 10.5281/zenodo.25101737
 * AVISO: Este módulo forma parte de la arquitectura original creada por
 * Orlando Dario Olaco Resendiz (orlando.cifrallab@gmail.com). Conserve este encabezado de autoría en cualquier copia.
 * ============================================================================
 */
package com.voynich.cifral.lab;

import android.app.AlertDialog;
import android.content.Context;
import android.graphics.Color;
import android.widget.ScrollView;
import android.widget.TextView;

public class DialogoProtocolo {
    private static final String[] TITULOS = {
        "1. DATOS — Transparencia del Corpus y Monte Carlo",
        "2. MÉTODO — Segmentación <P|R|S> y M-APAM",
        "3. HIPÓTESIS — Código Dual y Plantas Quimera",
        "4. EVIDENCIA — Paleografía y Erbario Alchemico",
        "5. ESTADO DEL ARTE — Historiografía y Aporte MMR"
    };

    private static final String[] CONTENIDOS = {
        "• Cero Contaminación Circular: Corpus aislado a 6 fuentes EVA puras (6,832 entradas morfotácticas consolidadas).\n\n" +
        "• Doble Capa Independiente: Glosa Histórica (ss. XIV–XV) y Marco Operativo Moderno.\n\n" +
        "• Falsabilidad Monte Carlo (N=1000, Seed=42):\n" +
        "  - Folio f1r.1 (Botánica): 100.0% real vs 0.67% azar (p = 0.00000).\n" +
        "  - Folios f75r + f78r (Balneológico): 100.0% real vs 0.00% azar.\n" +
        "  - Control Negativo (Latín Medieval): 0.00% falsos positivos.",

        "• Segmentación Morfotáctica <Prefijo | Raíz | Sufijo>: Descomposición sistemática de tokens EVA.\n\n" +
        "• Fonética M-APAM: Método de Alineación Posicional por Abreviaturas Medievales basado en taquigrafía de boticario del norte de Italia (s. XV).\n\n" +
        "• Reglas Posicionales:\n" +
        "  - Vocales: o = /o/ (aceite), a = /a/ (agua), e/ee = /e:/ (esencia), y final = /-i/.\n" +
        "  - Prefijos/Sufijos: qok- = /kok-/ (coquere), -dy = /-di/ (destilado), -ol = /-ol/ (oleum).\n\n" +
        "• Regla Paleográfica del 6 (Estatutos Speziali ss. XIV–XV): El dígito arábigo 6 se omitía en dosis por seguridad farmacéutica (evitando confusión con 0, 8 o dracma 3). Los glifos homólogos actúan como Punctus elevatus (pausa), prefijo tironiano con-/com- o sufijo -rum/-ur.\n\n" +
        "• Sistema Ponderal (Pondera et Mensurae): Integración de dracma, onza, libra, escrúpulo, manípulo, ana (āā) y modi distillandi (a bagno maria, per lambico).",

        "• Hipótesis del Código Dual (PROTOTIPO-MMR): Manual técnico operativo de farmacognosia y alquimia protegido en dos capas:\n" +
        "  1. Capa Textual (EVA): Fórmulas codificadas de extracción, destilación y dosificación.\n" +
        "  2. Capa Visual (Plantas Quimera): Ensamblajes modulares por virtudes siguiendo lectura vertical Raíz/Base -> Tallo/Vehículo -> Flor/Resultado (Índice ICO: 65.0%–74.0%).",

        "• Marco Histórico (Erbario Alchemico, ss. XIV–XV): Congruencia texto-imagen verificada en 226 caras (97 vs. 98 plantas).\n\n" +
        "• Paleografía de Taller (1404–1438): 5 manos coordinadas en el eje Norte de Italia (Venecia/Padua) y Región Alpina/Tirol.\n\n" +
        "• Estructura Codicológica: Folio bisagra f66r como índice tabular, circuito hidráulico en Rosetas (f85r–f86v) y concordancia Zodiaco–Botica (ff. 88r–102v).",

        "• Cifrado Bacon / Newbold (1921): Desacreditado por Manly (1931) por usar anagramas arbitrarios sin clave reproducible.\n\n" +
        "• Hipótesis del Engaño: Refutada por la regularidad estadística de Zipf y entropía condicional.\n\n" +
        "• Aporte CIFRAL LAB / MMR: Unifica por primera vez análisis morfotáctico, fonético, estadístico (Monte Carlo) e iconográfico (Índice ICO) en un entorno reproducible."
    };

    public static void mostrarMenu(Context ctx) {
        new AlertDialog.Builder(ctx)
            .setTitle("PROTOCOLO CIENTÍFICO (MS 408)")
            .setItems(TITULOS, (d, which) -> mostrarDetalle(ctx, TITULOS[which], CONTENIDOS[which]))
            .setNegativeButton("Cerrar", null)
            .show();
    }

    private static void mostrarDetalle(Context ctx, String titulo, String cuerpo) {
        ScrollView sv = new ScrollView(ctx);
        sv.setBackgroundColor(Color.parseColor("#141820"));
        sv.setPadding(36, 28, 36, 28);
        TextView tv = new TextView(ctx);
        tv.setText(cuerpo);
        tv.setTextColor(Color.parseColor("#E2E8F0"));
        tv.setTextSize(14f);
        tv.setLineSpacing(6f, 1.15f);
        sv.addView(tv);

        new AlertDialog.Builder(ctx)
            .setTitle(titulo)
            .setView(sv)
            .setPositiveButton("← Volver al Índice", (d, w) -> mostrarMenu(ctx))
            .setNegativeButton("Cerrar", null)
            .show();
    }
}
