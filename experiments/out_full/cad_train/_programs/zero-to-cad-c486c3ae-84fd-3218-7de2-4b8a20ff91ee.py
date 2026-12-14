import sand3d as s3d

OUTER_SIZE = 50.0
LENGTH = 80.0
WALL_THICKNESS = 1.5
CHAMFER_SIZE = 0.5
SLOT_WIDTH = 8.0
SLOT_HEIGHT = 30.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
HOLE_DEPTH = 8.0

INNER_SIZE = OUTER_SIZE - 2 * WALL_THICKNESS
RIB_LENGTH = LENGTH / 2
OUTER_HALF = OUTER_SIZE / 2
RIB_OFFSET = OUTER_HALF - WALL_THICKNESS - RIB_THICKNESS / 2
CUTTER_EXTRA = WALL_THICKNESS + CHAMFER_SIZE
SLOT_DEPTH = WALL_THICKNESS + 0.5
X_SHIFT = -7.5
Y_SHIFT = 7.5

body = s3d.at(s3d.box("Shell", OUTER_SIZE, OUTER_SIZE, LENGTH), x=X_SHIFT, y=Y_SHIFT, z=3)
s3d.chamfer(body, CHAMFER_SIZE)
cavity = s3d.at(s3d.box("Cavity", INNER_SIZE, INNER_SIZE, LENGTH - 2 * WALL_THICKNESS), x=X_SHIFT, y=Y_SHIFT, z=3 + WALL_THICKNESS)
s3d.cut(body, cavity)

rib = s3d.at(s3d.box("X rib", RIB_THICKNESS, RIB_LENGTH, RIB_HEIGHT), x=RIB_OFFSET + X_SHIFT, y=-RIB_LENGTH / 2 + Y_SHIFT)
rib_mirror = s3d.transform(s3d.copy(rib), mirror="x")
s3d.join(body, rib, rib_mirror)
rib_y = s3d.at(s3d.box("Y rib", RIB_LENGTH, RIB_THICKNESS, RIB_HEIGHT), x=RIB_LENGTH / 2 + X_SHIFT, y=RIB_OFFSET + Y_SHIFT)
rib_y_mirror = s3d.transform(s3d.copy(rib_y), mirror="y")
s3d.join(body, rib_y, rib_y_mirror)

slot = s3d.at(s3d.box("Slot cutter", SLOT_DEPTH + CUTTER_EXTRA, SLOT_WIDTH, SLOT_HEIGHT), x=OUTER_HALF - SLOT_DEPTH / 2 + CUTTER_EXTRA / 2 + X_SHIFT, y=Y_SHIFT, z=LENGTH / 2 + 3 - SLOT_HEIGHT / 2)
s3d.cut(body, slot)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(4, 1, HOLE_SPACING).move(x=X_SHIFT, y=Y_SHIFT, z=LENGTH + 3))