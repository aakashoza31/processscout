import sand3d as s3d

SIDE = 50.0
THICKNESS = 10.0
BASE_OFFSET = 25.0
CORNER_CHAMFER = 3.0
PIN_RADIUS = 1.85
PIN_LENGTH = 6.5
PIN_CHAMFER = 0.5
PIN_INSET = 4.0

base = s3d.box("Base", SIDE, SIDE, THICKNESS)
s3d.chamfer(base, CORNER_CHAMFER, edges="bottom")
s3d.chamfer(base, CORNER_CHAMFER, edges="side")
pin = s3d.cylinder("Pin", 2 * PIN_RADIUS, PIN_LENGTH)
s3d.chamfer(pin, PIN_CHAMFER, edges="top")
pins = s3d.at(pin, on=s3d.grid(2, 2, SIDE - 2 * PIN_INSET, SIDE - 2 * PIN_INSET), z=THICKNESS)
s3d.join(base, pins)