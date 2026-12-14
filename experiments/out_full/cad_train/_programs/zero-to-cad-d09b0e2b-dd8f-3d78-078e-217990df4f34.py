import sand3d as s3d

OUTER_DIAMETER = 80.0
LENGTH = 70.0
WALL_THICKNESS = 3.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = WALL_THICKNESS * 0.9
NUM_SLOTS = 8
TAB_WIDTH = 30.0
TAB_DEPTH = 5.0
TAB_HOLE_DIAMETER = 8.0
CHAMFER_SIZE = 0.3

part = s3d.cylinder("Part", OUTER_DIAMETER, LENGTH)
cavity = s3d.at(s3d.cylinder("Inner cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(part, cavity)
slot_center_radius = OUTER_DIAMETER / 2 - WALL_THICKNESS / 2 - SLOT_DEPTH / 2
slot = s3d.box("Slot cutter", SLOT_DEPTH, SLOT_WIDTH, LENGTH)
s3d.cut(part, s3d.at(slot, on=s3d.ring(NUM_SLOTS, slot_center_radius)))
recess = s3d.at(s3d.box("Tab recess cutter", TAB_WIDTH, TAB_WIDTH, TAB_DEPTH + WALL_THICKNESS), z=LENGTH - TAB_DEPTH - WALL_THICKNESS)
s3d.cut(part, recess)
s3d.hole(part, TAB_HOLE_DIAMETER)
s3d.chamfer(part, CHAMFER_SIZE, edges="top")