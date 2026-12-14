import sand3d as s3d

PLATE_LENGTH = 90
PLATE_WIDTH = 60
PLATE_THICKNESS = 10
PIN_RADIUS = 1
PIN_HEIGHT = 4

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
pins = s3d.at(s3d.cylinder("Pin", PIN_RADIUS * 2, PIN_HEIGHT), on=s3d.grid(4, 1, 18, 0).move(y=0, z=PLATE_THICKNESS))
s3d.join(plate, pins)