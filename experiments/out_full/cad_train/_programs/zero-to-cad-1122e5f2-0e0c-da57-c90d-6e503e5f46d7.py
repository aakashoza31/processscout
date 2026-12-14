import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_THICKNESS = 8.0
SIDE_RADIUS = 2.0
CRADLE_WIDTH = 40.0
CRADLE_DEPTH = 30.0
CRADLE_HEIGHT = 6.0
CRADLE_RADIUS = 3.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 15.0
CHAMFER = 0.5
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0

plate = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=SIDE_RADIUS), BASE_THICKNESS)
recess = s3d.extrude("cradle cutter", s3d.rect(CRADLE_WIDTH, CRADLE_DEPTH, r=CRADLE_RADIUS), CRADLE_HEIGHT + BASE_THICKNESS, on=plate.face("top"))
recess = s3d.at(recess, z=-CRADLE_HEIGHT)
s3d.cut(plate, recess)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))
s3d.chamfer(plate, CHAMFER, edges="bottom", angle=30)
