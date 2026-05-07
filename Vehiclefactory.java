class VehicleFactory {

    public Vehicle getVehicle(String vehicle) {

        if (vehicle.equalsIgnoreCase("car")) {
            return new Car();
        }

        else if (vehicle.equalsIgnoreCase("bike")) {
            return new Bike();
        }

        else {
            return null;
        }
    }
}