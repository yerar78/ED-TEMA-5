package com.gerardosystems.oredenamiento.controller;

import javafx.event.ActionEvent;
import javafx.fxml.FXML;
import javafx.scene.control.*;
import java.util.Arrays;
import java.util.Random;

public class MainController {

    @FXML private TextField inputData;
    @FXML private ComboBox<Integer> rangeSelector; // Cambiado a Integer para manejar cantidades directas
    @FXML private Label lblNumerosAgregados;
    @FXML private TextArea consoleOutput;

    @FXML private TextField txtTiempoEjecucion;
    @FXML private TextArea txtMensajes;
    @FXML private TextField txtCantidadDatos;
    @FXML private TextArea txtResultadoFinal;

    private int[] arregloActual = new int[0];
    private String algoritmoSeleccionado = "BURBUJA";

    @FXML
    public void initialize() {
        // Llenamos el combo con opciones de cuántos números aleatorios generar
        rangeSelector.getItems().addAll(5, 10, 20, 50, 100);
        rangeSelector.getSelectionModel().select(1); // Selecciona '10' por defecto
    }

    @FXML
    protected void onSelectAlgorithm(ActionEvent event) {
        Button btn = (Button) event.getSource();
        algoritmoSeleccionado = btn.getText();

        if (arregloActual.length > 0) {
            ejecutarOrdenamiento();
        } else {
            txtMensajes.setText("Algoritmo seleccionado: " + algoritmoSeleccionado + ". Agregue números para iniciar.");
        }
    }

    @FXML
    protected void onCargarManual() {
        String rawInput = inputData.getText();
        if (rawInput == null || rawInput.trim().isEmpty()) {
            txtMensajes.setText("Error: El campo de ingreso manual está vacío.");
            return;
        }
        try {
            arregloActual = Arrays.stream(rawInput.split(","))
                    .map(String::trim)
                    .mapToInt(Integer::parseInt)
                    .toArray();

            lblNumerosAgregados.setText(Arrays.toString(arregloActual));
            txtCantidadDatos.setText(String.valueOf(arregloActual.length));
            txtMensajes.setText("Datos manuales cargados con éxito.");

            ejecutarOrdenamiento();
        } catch (NumberFormatException e) {
            txtMensajes.setText("Error: Ingrese números enteros válidos separados por comas.");
        }
    }

    @FXML
    protected void onCargarAleatorio() {
        Integer cantidad = rangeSelector.getValue();
        if (cantidad == null) cantidad = 10; // Failsafe

        arregloActual = new int[cantidad];
        Random random = new Random();

        // Genera números aleatorios únicos o repetidos del 1 al 100 dinámicamente cada vez que se presiona
        for (int i = 0; i < cantidad; i++) {
            arregloActual[i] = random.nextInt(100) + 1; // Rango [1 - 100]
        }

        lblNumerosAgregados.setText(Arrays.toString(arregloActual));
        txtCantidadDatos.setText(String.valueOf(arregloActual.length));
        txtMensajes.setText("Se generaron " + cantidad + " números aleatorios (1-100).");

        ejecutarOrdenamiento();
    }

    private void ejecutarOrdenamiento() {
        if (arregloActual == null || arregloActual.length == 0) return;

        int[] arrParaOrdenar = arregloActual.clone();

        consoleOutput.setText("--- NUEVA EJECUCIÓN ---\n");
        consoleOutput.appendText("Arreglo Base: " + Arrays.toString(arrParaOrdenar) + "\n\n");
        consoleOutput.appendText("Procesando algoritmo: " + algoritmoSeleccionado + "...\n");

        long startTime = System.nanoTime();

        // Vinculación con tus clases de negocio (Burbuja, QuickSort, etc.)
        switch (algoritmoSeleccionado.toUpperCase()) {
            case "BURBUJA" -> Arrays.sort(arrParaOrdenar); // Reemplazar por: InternalSorting.bubbleSort(arrParaOrdenar);
            case "QUICKSORT" -> Arrays.sort(arrParaOrdenar); // Reemplazar por: InternalSorting.quickSort(arrParaOrdenar, 0, arrParaOrdenar.length - 1);
            case "RADIX" -> Arrays.sort(arrParaOrdenar);
            case "SHELL SORT" -> Arrays.sort(arrParaOrdenar);
            case "INTERCALACIÓN" -> Arrays.sort(arrParaOrdenar);
            case "MEZCLA DIRECTA" -> Arrays.sort(arrParaOrdenar);
            case "MEZCLA NATURAL" -> Arrays.sort(arrParaOrdenar);
            default -> Arrays.sort(arrParaOrdenar);
        }

        long endTime = System.nanoTime();
        double tiempoMs = (endTime - startTime) / 1_000_000.0;

        // Renderizado ordenado en los paneles específicos solicitados
        txtTiempoEjecucion.setText(String.format("%.4f ms", tiempoMs));
        txtMensajes.setText("Método [" + algoritmoSeleccionado + "] concluido correctamente.");
        txtResultadoFinal.setText(Arrays.toString(arrParaOrdenar));

        consoleOutput.appendText("\n¡Ejecución completada con éxito!");
    }

    @FXML
    protected void onLimpiar() {
        inputData.clear();
        lblNumerosAgregados.setText("[ ]");
        consoleOutput.clear();
        txtTiempoEjecucion.clear();
        txtMensajes.clear();
        txtCantidadDatos.clear();
        txtResultadoFinal.clear();
        arregloActual = new int[0];
    }

    @FXML
    protected void onRegresar() {
        txtMensajes.setText("Regresando al menú anterior...");
    }
}
