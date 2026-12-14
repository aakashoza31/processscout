import sand3d as s3d
import math

LENGTH = 80.0
WIDTH = 30.0
THICKNESS = 10.0
WALL_THICKNESS = 2.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 60.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
NUM_HOLES = 5
CHAMFER_ANGLE_DEG = 30.0
TAB_LENGTH = 20.0
TAB_WIDTH = 10.0

body = s3d.extrude("Bracket", s3d.rect(LENGTH, WIDTH), THICKNESS)
s3d.chamfer(body, WALL_THICKNESS * math.tan(math.radians(CHAMFER_ANGLE_DEG)), edges="side")
cavity = s3d.at(s3d.box("Cavity", LENGTH - 2 * WALL_THICKNESS, WIDTH - 2 * WALL_THICKNESS, THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
slot = s3d.at(s3d.box("Slot", SLOT_LENGTH, SLOT_WIDTH, WALL_THICKNESS * 2), y=-(WIDTH / 2 - SLOT_WIDTH / 2), z=THICKNESS - WALL_THICKNESS)
s3d.cut(body, slot)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING).move(y=WIDTH / 4))