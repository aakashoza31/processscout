import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
BASE_THICKNESS = 5.0
POCKET_LEN = 30.0
POCKET_WID = 20.0
SLOT_LEN = 60.0
SLOT_WID = 5.0
SLOT_DEPTH = BASE_THICKNESS + 2.0
CHAMFER_SIZE = 0.8
NUM_TOP_SLOTS = 4
EDGE_MARGIN = 10.0
RIB_WIDTH = 40.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 3.0
SIDE_NUM = 3
SIDE_SLOT_LEN = 15.0
SIDE_SLOT_WID = 4.0
SIDE_SLOT_DEPTH = BASE_THICKNESS + 1.0

part = s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
pocket = s3d.extrude("Pocket", s3d.rect(POCKET_LEN, POCKET_WID), BLOCK_HEIGHT + 2.0, both=True)
s3d.cut(part, pocket)
top_spacing = (BLOCK_WIDTH - 2 * EDGE_MARGIN - NUM_TOP_SLOTS * SLOT_WID) / (NUM_TOP_SLOTS - 1)
top_pitch = SLOT_WID + top_spacing
top_cutters = s3d.at(s3d.box("Top slot", SLOT_LEN, SLOT_WID, SLOT_DEPTH + 2.0), on=s3d.grid(1, NUM_TOP_SLOTS, 0, top_pitch), z=BLOCK_HEIGHT - SLOT_DEPTH)
s3d.cut(part, top_cutters)
side_spacing = (BLOCK_HEIGHT - 2 * EDGE_MARGIN - SIDE_NUM * SIDE_SLOT_WID) / (SIDE_NUM - 1)
side_pitch = SIDE_SLOT_WID + side_spacing
side_cutters = s3d.at(s3d.box("Side slot", SIDE_SLOT_DEPTH + 2.0, SIDE_SLOT_LEN, SIDE_SLOT_WID), on=s3d.grid(1, SIDE_NUM, 0, side_pitch).move(z=2), x=BLOCK_LENGTH / 2 - SIDE_SLOT_DEPTH + (SIDE_SLOT_DEPTH + 2.0) / 2)
s3d.cut(part, side_cutters)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), z=RIB_HEIGHT / 2)
s3d.join(part, rib)
s3d.chamfer(part, CHAMFER_SIZE, edges="side")