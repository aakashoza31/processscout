import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
POCKET_LENGTH = 40.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 10.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 12.0
FILLET_RADIUS = 1.5
RIB_THICKNESS = 4.0
RIB_HEIGHT = 12.0
RIB_SPACING = 10.0

plate = s3d.at(s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT), x=2, y=-1, z=10)

def rib(y):
    return s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, BLOCK_HEIGHT), x=-40, y=y, z=0)

plate = s3d.join(plate, rib(-21), rib(-7), rib(7), rib(21))
s3d.pocket(plate, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, on=[(0, 0), (HOLE_OFFSET_X, HOLE_OFFSET_Y), (-HOLE_OFFSET_X, HOLE_OFFSET_Y), (-HOLE_OFFSET_X, -HOLE_OFFSET_Y), (HOLE_OFFSET_X, -HOLE_OFFSET_Y)])
s3d.fillet(plate, FILLET_RADIUS, edges="top")