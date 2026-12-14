import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 5.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 12.0
RIB_SPACING = (BASE_WIDTH - 3 * RIB_WIDTH) / 4.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = BASE_LENGTH * 0.6
CHAMFER_SIZE = 0.8

bracket = s3d.box("bracket", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
rib = s3d.at(s3d.box("rib", BASE_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=BASE_THICKNESS)
ribs = s3d.at(rib, y=-(RIB_WIDTH + RIB_SPACING)), s3d.at(s3d.copy(rib), y=0), s3d.at(s3d.copy(rib), y=RIB_WIDTH + RIB_SPACING)
s3d.join(bracket, ribs)
slot = s3d.at(s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, BASE_THICKNESS + RIB_HEIGHT + 2 * CHAMFER_SIZE), z=-CHAMFER_SIZE)
s3d.cut(bracket, slot)
s3d.chamfer(bracket, CHAMFER_SIZE, edges="side")