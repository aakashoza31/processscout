import sand3d as s3d

BRACKET_LENGTH = 80
BRACKET_WIDTH = 40
BRACKET_THICKNESS = 6
RIB_HEIGHT = 10
RIB_WIDTH = 30
RIB_THICKNESS = 4
HOLE_DIAMETER = 6
HOLE_DEPTH = 8
HINGE_GAP_WIDTH = 12
HINGE_GAP_HEIGHT = 20
CHAMFER_LENGTH = 1.5

boolean_extra = BRACKET_THICKNESS / 100
plate = s3d.box("base plate", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
gap = s3d.at(s3d.box("hinge gap", HINGE_GAP_WIDTH + boolean_extra, HINGE_GAP_HEIGHT, BRACKET_THICKNESS + 2 * boolean_extra), x=BRACKET_LENGTH / 2 - HINGE_GAP_WIDTH / 2 + boolean_extra / 2)
s3d.cut(plate, gap)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=-BRACKET_LENGTH / 4, y=-BRACKET_WIDTH / 2 + RIB_WIDTH / 2)
s3d.chamfer(rib, CHAMFER_LENGTH, edges="top")
s3d.join(plate, rib)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=(-BRACKET_LENGTH / 4, 0, RIB_HEIGHT))