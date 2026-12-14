import sand3d as s3d

PLATE_WIDTH = 250.0
PLATE_HEIGHT = 200.0
PLATE_THICKNESS = 5.0
PIN_RADIUS = 5.0
PIN_HEIGHT = 10.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
# Pin centres relative to the centred plate, recovered from the source sketch (mm).
PIN_CENTRES = [(-58.49, 52.22), (76.51, 52.22), (-58.49, -72.78), (76.51, 7.22)]
pins = s3d.at(s3d.cylinder("Pin", 2 * PIN_RADIUS, PIN_HEIGHT), on=[s3d.Frame((x, y, PLATE_THICKNESS)) for x, y in PIN_CENTRES])
s3d.join(plate, pins)