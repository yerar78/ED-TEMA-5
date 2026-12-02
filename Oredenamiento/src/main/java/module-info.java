module com.gerardosystems.oredenamiento {
    requires javafx.controls;
    requires javafx.fxml;

    requires org.controlsfx.controls;
    requires org.kordamp.ikonli.javafx;
    requires org.kordamp.bootstrapfx.core;


    opens com.gerardosystems.oredenamiento to javafx.fxml;
    exports com.gerardosystems.oredenamiento;
    opens com.gerardosystems.oredenamiento.controller to javafx.fxml;
    exports com.gerardosystems.oredenamiento.controller;



    opens com.gerardosystems.oredenamiento.clase to javafx.fxml;
    exports com.gerardosystems.oredenamiento.clase;
}