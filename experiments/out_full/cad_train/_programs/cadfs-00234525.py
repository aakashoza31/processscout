import sand3d as s3d

PLATE_WIDTH = 150.0
PLATE_HEIGHT = 150.0
PLATE_THICKNESS = 1.5
PIN_RADIUS = 3.0
PIN_HEIGHT = 20.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
pins = s3d.at(s3d.cylinder("Pins", 2 * PIN_RADIUS, PIN_HEIGHT), on=s3d.grid(2, 1, 65.0), y=40.0)
s3d.join(plate, pins)