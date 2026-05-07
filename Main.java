public class Main {

    public static void main(String[] args) {

        // Singleton Pattern
        Logger logger1 = Logger.getInstance();
        Logger logger2 = Logger.getInstance();

        logger1.log("Application Started");

        System.out.println(logger1 == logger2);

        // Factory Pattern
        VehicleFactory factory = new VehicleFactory();

        Vehicle v1 = factory.getVehicle("car");
        v1.vehicleType();

        Vehicle v2 = factory.getVehicle("bike");
        v2.vehicleType();
    }
}