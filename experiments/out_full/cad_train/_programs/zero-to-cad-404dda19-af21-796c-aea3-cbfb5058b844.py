import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 40.0
LEAF_THICKNESS = 8.0
WALL_THICKNESS = 2.0
HINGE_RADIUS = 6.0
HINGE_LENGTH = 20.0
COUNTERSINK_DIAMETER = 6.0
COUNTERSINK_DEPTH = 2.5
NUM_HOLES = 3
FILLET_RADIUS = 1.5
HOLE_OFFSET_FROM_EDGE = 5.0

pin_x = LEAF_LENGTH / 2 - HINGE_LENGTH / 2
leaf = s3d.box("Leaf", LEAF_LENGTH, LEAF_WIDTH, LEAF_THICKNESS)
pin = s3d.at(s3d.cylinder("Hinge pin", 2 * HINGE_RADIUS, LEAF_THICKNESS + HINGE_LENGTH), x=pin_x)
s3d.join(leaf, pin)

cavity = s3d.at(s3d.box("Leaf cavity", LEAF_LENGTH - 2 * WALL_THICKNESS, LEAF_WIDTH - 2 * WALL_THICKNESS, LEAF_THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
inner_pin_height = LEAF_THICKNESS + HINGE_LENGTH - 2 * WALL_THICKNESS
inner_pin = s3d.at(s3d.cylinder("Pin cavity", 2 * (HINGE_RADIUS - WALL_THICKNESS), inner_pin_height), x=pin_x, z=WALL_THICKNESS)
s3d.join(cavity, inner_pin)
s3d.cut(leaf, cavity)

hole_y = LEAF_WIDTH / 2 - WALL_THICKNESS - HOLE_OFFSET_FROM_EDGE
hole_pitch = (LEAF_LENGTH - 2 * WALL_THICKNESS) / (NUM_HOLES + 1)
hole_x = -LEAF_LENGTH / 2 + WALL_THICKNESS + hole_pitch
s3d.hole(leaf, COUNTERSINK_DIAMETER, depth=WALL_THICKNESS * 2, on=s3d.grid(NUM_HOLES, 1, hole_pitch).move(x=hole_x, y=hole_y, z=LEAF_THICKNESS))
s3d.fillet(leaf, FILLET_RADIUS, edges="side")