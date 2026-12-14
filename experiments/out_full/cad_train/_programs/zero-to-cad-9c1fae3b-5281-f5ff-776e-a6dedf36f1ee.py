import sand3d as s3d

JAW_LENGTH = 80.0
JAW_HEIGHT = 30.0
TIP_LENGTH = 10.0
TIP_HEIGHT = 5.0
JAW_THICKNESS = 8.0
CLEARANCE_SLOT_WIDTH = 6.0
SLOT_MARGIN = 4.0
POCKET_WIDTH = 10.0
POCKET_DEPTH = 3.0
RIB_HEIGHT = 4.0
RIB_OFFSET_X = 12.0
RIB_OFFSET_Y = 6.0
CHAMFER_DIST = 0.8

rib_length = JAW_LENGTH - 2 * RIB_OFFSET_X
rib_width = JAW_HEIGHT - 2 * RIB_OFFSET_Y
jaw = s3d.at(s3d.extrude("Jaw", s3d.poly([(-26, -10.5), (JAW_LENGTH - TIP_LENGTH - 26, -10.5), (JAW_LENGTH - 26, TIP_HEIGHT - 10.5), (JAW_LENGTH - 26, JAW_HEIGHT - 10.5), (-26, JAW_HEIGHT - 10.5)]), JAW_THICKNESS), z=RIB_HEIGHT)
slot = s3d.at(s3d.extrude("Slot cutter", s3d.rect(CLEARANCE_SLOT_WIDTH, JAW_HEIGHT - 2 * SLOT_MARGIN), JAW_THICKNESS + 2 * CHAMFER_DIST), x=14, y=4.5, z=RIB_HEIGHT - CHAMFER_DIST)
s3d.cut(jaw, slot)
s3d.pocket(jaw, s3d.rect(POCKET_WIDTH, JAW_HEIGHT - 2 * SLOT_MARGIN), depth=POCKET_DEPTH, on=jaw.face("bottom").move(x=49, y=4.5))
rib = s3d.at(s3d.box("Rib", rib_length, rib_width, RIB_HEIGHT), x=-26, y=-10.5, z=0)
s3d.join(jaw, rib)
s3d.chamfer(jaw, CHAMFER_DIST)