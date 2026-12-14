import sand3d as s3d

TOTAL_LENGTH = 80.0
TOTAL_WIDTH = 30.0
TOTAL_HEIGHT = 15.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 3.0
RIB_SPACING = 6.0
MARGIN = 2.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 4.0
SLOT_LENGTH = TOTAL_LENGTH * 0.6
SLOT_DEPTH = TOTAL_WIDTH * 0.4
CHAMFER_DIST = 0.5

handle = s3d.box("Handle", TOTAL_LENGTH, TOTAL_WIDTH, TOTAL_HEIGHT)
ribs = s3d.at(s3d.box("Rib", TOTAL_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=TOTAL_HEIGHT)
ribs = s3d.at(ribs, on=s3d.grid(1, 3, 0, RIB_WIDTH + RIB_SPACING).move(y=-MARGIN / 2))
s3d.join(handle, ribs)
slot_center_z = 3 * RIB_WIDTH * RIB_HEIGHT * (TOTAL_HEIGHT / 2 + RIB_HEIGHT / 2) / (TOTAL_WIDTH * TOTAL_HEIGHT + 3 * RIB_WIDTH * RIB_HEIGHT)
cutter = s3d.at(s3d.box("SlotCutter", SLOT_DEPTH + 2 * CHAMFER_DIST, SLOT_LENGTH, SLOT_HEIGHT), x=TOTAL_LENGTH / 2 - SLOT_DEPTH / 2 + CHAMFER_DIST, z=slot_center_z)
s3d.cut(handle, cutter)
s3d.chamfer(handle, CHAMFER_DIST, angle=30)