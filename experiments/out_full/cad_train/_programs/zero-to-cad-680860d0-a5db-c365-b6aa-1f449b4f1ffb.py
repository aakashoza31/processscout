import sand3d as s3d

KNOB_WIDTH = 70
KNOB_HEIGHT = 20
KNOB_THICKNESS = 8
CYL_RADIUS = 12
CYL_HEIGHT = 15
WALL_THICKNESS = 2
NOTCH_WIDTH = 8
NOTCH_DEPTH = 4
HOLE_SPACING = 22
HOLE_DIAMETER = 5.5
CHAMFER_SIZE = 0.8
FILLET_RADIUS = 2

base = s3d.box("Knob", KNOB_WIDTH, KNOB_HEIGHT, KNOB_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
post = s3d.at(s3d.cylinder("Central cylinder", 2 * CYL_RADIUS, CYL_HEIGHT), z=KNOB_THICKNESS)
s3d.fillet(post, FILLET_RADIUS, edges="top")
notch = s3d.at(s3d.box("spring notch", WALL_THICKNESS, NOTCH_DEPTH, NOTCH_WIDTH), x=KNOB_WIDTH / 2 - WALL_THICKNESS / 2, y=-KNOB_HEIGHT / 2 + NOTCH_WIDTH / 2, z=0)
s3d.cut(base, notch)
s3d.hole(base, HOLE_DIAMETER, depth=KNOB_HEIGHT + KNOB_THICKNESS + CYL_HEIGHT, on=s3d.grid(3, 1, HOLE_SPACING).move(x=-KNOB_WIDTH / 2 + HOLE_SPACING, z=KNOB_THICKNESS / 2).turn(rx=90))