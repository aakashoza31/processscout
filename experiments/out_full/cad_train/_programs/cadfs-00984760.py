import sand3d as s3d

PLATE_WIDTH = 50
PLATE_HEIGHT = 50
PLATE_THICKNESS = 5
PIN_SPACING = 30
PIN_RADIUS = 5
PIN_LENGTH = 20
PIN_OVERLAP = 0.01

plate = s3d.at(s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS), z=PIN_LENGTH)
pins = s3d.at(s3d.cylinder("Pin", 2 * PIN_RADIUS, PIN_LENGTH + PIN_OVERLAP), on=s3d.grid(2, 1, PIN_SPACING), z=0)
s3d.join(plate, pins)