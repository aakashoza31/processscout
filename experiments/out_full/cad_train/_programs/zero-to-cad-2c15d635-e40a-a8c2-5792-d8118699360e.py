import sand3d as s3d

RAIL_LENGTH = 100.0
RAIL_WIDTH = 30.0
RAIL_HEIGHT = 20.0
BASE_THICKNESS = 4.0
SLOT_WIDTH = 8.0
SLOT_DEPTH = 6.0
KEYWAY_WIDTH = 4.0
KEYWAY_DEPTH = 6.0
CHAMFER_DIST = 0.5
HOLE_DIA = 3.0
HOLE_SPACING = 25.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 15.0
RIB_OFFSET = 2.0

rail = s3d.extrude("rail", s3d.poly([
    (-RAIL_WIDTH / 2, -RAIL_HEIGHT / 2),
    (-RAIL_WIDTH / 2, -RAIL_HEIGHT / 2 + RIB_OFFSET),
    (-RAIL_WIDTH / 2 - RIB_WIDTH, -RAIL_HEIGHT / 2 + RIB_OFFSET),
    (-RAIL_WIDTH / 2 - RIB_WIDTH, -RAIL_HEIGHT / 2 + RIB_OFFSET + RIB_HEIGHT),
    (-RAIL_WIDTH / 2, -RAIL_HEIGHT / 2 + RIB_OFFSET + RIB_HEIGHT),
    (-RAIL_WIDTH / 2, RAIL_HEIGHT / 2),
    (RAIL_WIDTH / 2, RAIL_HEIGHT / 2),
    (RAIL_WIDTH / 2, -RAIL_HEIGHT / 2 + RIB_OFFSET + RIB_HEIGHT),
    (RAIL_WIDTH / 2 + RIB_WIDTH, -RAIL_HEIGHT / 2 + RIB_OFFSET + RIB_HEIGHT),
    (RAIL_WIDTH / 2 + RIB_WIDTH, -RAIL_HEIGHT / 2 + RIB_OFFSET),
    (RAIL_WIDTH / 2, -RAIL_HEIGHT / 2 + RIB_OFFSET),
    (RAIL_WIDTH / 2, -RAIL_HEIGHT / 2),
], chamfer=CHAMFER_DIST), RAIL_LENGTH)
s3d.cut(rail, s3d.at(s3d.box("top_slot", SLOT_WIDTH, SLOT_DEPTH, SLOT_DEPTH + CHAMFER_DIST + 1.0), y=RAIL_HEIGHT / 2 - SLOT_DEPTH / 2, z=RAIL_LENGTH - (SLOT_DEPTH + CHAMFER_DIST + 1.0) / 2))
keyway_clearance = CHAMFER_DIST + 1.0
keyway_cutter_width = KEYWAY_DEPTH + keyway_clearance
s3d.cut(rail, s3d.at(s3d.box("side_keyway", keyway_cutter_width, KEYWAY_WIDTH, RAIL_LENGTH + 2.0 * keyway_clearance), x=RAIL_WIDTH / 2 + RIB_WIDTH - keyway_cutter_width / 2, z=RAIL_LENGTH / 2))
s3d.hole(rail, HOLE_DIA, on=s3d.grid(2, 1, HOLE_SPACING))