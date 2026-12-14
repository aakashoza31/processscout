import sand3d as s3d

PLATE_LENGTH = 70.0
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 8.0
RIB_HEIGHT = 6.0
RIB_THICKNESS = 2.0
RIB_SPACING = 8.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 5.0
BASE_CHAMFER = 1.0
HINGE_PIN_DIAMETER = 10.0
HINGE_PIN_OFFSET = 12.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 12.0

plate = s3d.box("Bracket", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.hole(plate, 2 * HINGE_PIN_DIAMETER)

def rib(y):
    return s3d.at(s3d.box("Rib", PLATE_LENGTH - 2 * HINGE_PIN_OFFSET, RIB_THICKNESS, RIB_HEIGHT), y=y, z=PLATE_THICKNESS)

s3d.join(plate, rib(-11.0), rib(-1.0), rib(9.0))
hole_frames = s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y, on=plate.face("bottom"))
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH + BASE_CHAMFER, on=hole_frames)
s3d.chamfer(plate, BASE_CHAMFER, edges="bottom")