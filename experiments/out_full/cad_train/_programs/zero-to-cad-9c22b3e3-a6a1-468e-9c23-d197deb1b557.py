import sand3d as s3d

RAIL_LENGTH = 80.0
RAIL_WIDTH = 20.0
RAIL_THICKNESS = 5.0
SLOT_LENGTH = 60.0
SLOT_WIDTH = 4.0
CHAMFER_SIZE = 0.5
POCKET_LENGTH = 12.0
POCKET_WIDTH = 8.0
POCKET_DEPTH = 2.5
POCKET_OFFSET = 12.0
HOLE_DIAMETER = 3.0
HOLE_DEPTH = 3.0
HOLE_COUNT = 5
EDGE_MARGIN = 10.0

rail = s3d.extrude("rail", s3d.rect(RAIL_LENGTH, RAIL_WIDTH, chamfer=CHAMFER_SIZE), RAIL_THICKNESS)
slot = s3d.at(s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), RAIL_THICKNESS + 2 * CHAMFER_SIZE, both=True), z=RAIL_THICKNESS / 2)
s3d.cut(rail, slot)
pocket_center_x = -RAIL_LENGTH / 2 + POCKET_OFFSET + POCKET_LENGTH / 2
pocket = s3d.at(s3d.box("pocket cutter", POCKET_LENGTH, POCKET_WIDTH, POCKET_DEPTH + CHAMFER_SIZE), x=pocket_center_x, z=RAIL_THICKNESS - POCKET_DEPTH - CHAMFER_SIZE)
s3d.cut(rail, pocket)
hole_start_x = -RAIL_LENGTH / 2 + EDGE_MARGIN
hole_spacing = (RAIL_LENGTH - 2 * EDGE_MARGIN) / (HOLE_COUNT - 1)
hole_frames = s3d.grid(HOLE_COUNT, 1, hole_spacing).move(x=hole_start_x + (HOLE_COUNT - 1) * hole_spacing / 2)
s3d.hole(rail, HOLE_DIAMETER, depth=HOLE_DEPTH, on=hole_frames)
