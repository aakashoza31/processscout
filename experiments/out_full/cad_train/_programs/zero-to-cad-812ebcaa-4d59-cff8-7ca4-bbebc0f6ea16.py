import sand3d as s3d
INNER_DIA = 10.0
OUTER_DIA = 30.0
COLLAR_LEN = 15.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 6.0
CHAMFER_LEN = 0.3
SLOT_WIDTH = 2.0
SLOT_LENGTH = 8.0
SLOT_DEPTH = 3.0
SLOT_ANGLE_OFFSET = 90.0
inner_r = INNER_DIA / 2
outer_r = OUTER_DIA / 2
rib_start = (COLLAR_LEN - RIB_WIDTH) / 2
rib_end = rib_start + RIB_WIDTH
collar = s3d.revolve("Collar", [(inner_r, 0), (outer_r, 0), (outer_r, rib_start), (outer_r + RIB_HEIGHT, rib_start), (outer_r + RIB_HEIGHT, rib_end), (outer_r, rib_end), (outer_r, COLLAR_LEN), (inner_r, COLLAR_LEN)])
s3d.chamfer(collar, CHAMFER_LEN)
slot_tool = s3d.box("Slot cutter", SLOT_DEPTH, SLOT_WIDTH, SLOT_LENGTH)
slot_frames = s3d.ring(2, outer_r + RIB_HEIGHT, start=SLOT_ANGLE_OFFSET, angle=180).move(z=COLLAR_LEN / 2 - SLOT_LENGTH / 2)
s3d.cut(collar, s3d.at(slot_tool, on=slot_frames))