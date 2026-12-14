import sand3d as s3d

OUTER_RADIUS = 30.0
LENGTH = 60.0
WALL_THICKNESS = 2.0
SLOT_DEPTH = 4.0
SLOT_WIDTH = 10.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 20.0
CHAMFER_SIZE = 0.5
CUT_LENGTH = WALL_THICKNESS + 0.5

body = s3d.cylinder("Shell", OUTER_RADIUS * 2, LENGTH)
cavity = s3d.cylinder("Cavity", (OUTER_RADIUS - WALL_THICKNESS) * 2, LENGTH - 2 * WALL_THICKNESS)
s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)
slot = s3d.box("Slot cutter", SLOT_DEPTH, SLOT_WIDTH, LENGTH)
s3d.at(slot, x=OUTER_RADIUS - WALL_THICKNESS / 2)
s3d.cut(body, slot)
s3d.chamfer(body, CHAMFER_SIZE, edges="top bottom")