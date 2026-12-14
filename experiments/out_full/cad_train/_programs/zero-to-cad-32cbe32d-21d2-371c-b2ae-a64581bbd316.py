import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 50.0
HOUSING_DEPTH = 30.0
WALL_THICKNESS = 5.0
SPLIT_GAP = 2.0
SPLIT_OFFSET = 10.0
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 8.0
SLOT_PITCH = 10.0
NUM_SLOTS = 5
HOLE_DIAMETER = 5.0
CHAMFER_DISTANCE = 1.0

inner_w = OUTER_WIDTH - 2 * WALL_THICKNESS
inner_h = OUTER_HEIGHT - 2 * WALL_THICKNESS
outer = s3d.box("CaliperHousing", OUTER_WIDTH, OUTER_HEIGHT, HOUSING_DEPTH)
interior = s3d.at(s3d.box("Interior", inner_w, inner_h, HOUSING_DEPTH + 2 * (WALL_THICKNESS + HOUSING_DEPTH)), z=HOUSING_DEPTH / 2 - (HOUSING_DEPTH + 2 * (WALL_THICKNESS + HOUSING_DEPTH)) / 2)
s3d.cut(outer, interior)
split = s3d.at(s3d.box("SplitCut", SPLIT_GAP, inner_h, HOUSING_DEPTH + 2 * (WALL_THICKNESS + HOUSING_DEPTH)), y=SPLIT_OFFSET, z=HOUSING_DEPTH / 2 - (HOUSING_DEPTH + 2 * (WALL_THICKNESS + HOUSING_DEPTH)) / 2)
s3d.cut(outer, split)
slot_tool = s3d.box("Slot", OUTER_WIDTH + 2 * (WALL_THICKNESS + HOUSING_DEPTH), SLOT_WIDTH, SLOT_HEIGHT)
slots = s3d.at(slot_tool, on=[s3d.Frame((0, 0, 0)), s3d.Frame((0, 0, SLOT_PITCH)), s3d.Frame((0, 0, 2 * SLOT_PITCH)), s3d.Frame((0, 0, 3 * SLOT_PITCH)), s3d.Frame((0, 0, 4 * SLOT_PITCH))], z=HOUSING_DEPTH / 2 - OUTER_HEIGHT / 2 + SLOT_PITCH / 2)
s3d.cut(outer, slots)
s3d.chamfer(outer, CHAMFER_DISTANCE, angle=30)
