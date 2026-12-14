import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_HEIGHT = 10.0
CORNER_RADIUS = 5.0
RIB_WIDTH = 5.0
RECESS_LENGTH = 40.0
RECESS_WIDTH = 40.0
RECESS_DEPTH = 5.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 6.0
HOLE_SPACING = 30.0
CHAMFER_SIZE = 1.0
FILLET_RADIUS = 2.0

plate = s3d.box("plate", BASE_LENGTH, BASE_WIDTH, BASE_HEIGHT)
rib_length = BASE_LENGTH - 2 * CORNER_RADIUS
rib_offset_y = BASE_WIDTH / 2 - RIB_WIDTH / 2
rib_offset_x = BASE_LENGTH / 2 - RIB_WIDTH / 2
ribs = [
    s3d.at(s3d.box("rib", RIB_WIDTH, rib_length, BASE_HEIGHT), y=rib_offset_y),
    s3d.at(s3d.box("rib", RIB_WIDTH, rib_length, BASE_HEIGHT), y=-rib_offset_y),
    s3d.at(s3d.box("rib", rib_length, RIB_WIDTH, BASE_HEIGHT), x=rib_offset_x),
    s3d.at(s3d.box("rib", rib_length, RIB_WIDTH, BASE_HEIGHT), x=-rib_offset_x),
]
s3d.join(plate, ribs)
s3d.hole(plate, BASE_WIDTH / 6, on=[(-BASE_LENGTH / 4, 0), (BASE_LENGTH / 4, 0)])
s3d.pocket(plate, s3d.rect(RECESS_LENGTH, RECESS_WIDTH), depth=RECESS_DEPTH)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))
s3d.chamfer(plate, CHAMFER_SIZE, angle=20)
s3d.fillet(plate, FILLET_RADIUS, edges="top")