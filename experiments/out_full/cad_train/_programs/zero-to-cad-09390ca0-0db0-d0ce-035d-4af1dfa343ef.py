import sand3d as s3d
TOTAL_WIDTH = 80
TOTAL_HEIGHT = 30
LENGTH = 80
WALL_THICKNESS = 5
CHANNEL_WIDTH = 30
CHANNEL_DEPTH = 20
WAVE_AMPLITUDE = 3
WAVE_COUNT = 4
RIB_WIDTH = 4
RIB_HEIGHT = 10
RIB_LENGTH = LENGTH - 20
SLOT_WIDTH = 12
SLOT_HEIGHT = 6
CHAMFER_SIZE = 2

base = s3d.box("result", TOTAL_WIDTH, LENGTH, TOTAL_HEIGHT)
start_x = -TOTAL_WIDTH / 2 + WALL_THICKNESS
rib_center_x = start_x + RIB_WIDTH / 2
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), x=rib_center_x)
s3d.join(base, rib)
slot_center_x = start_x + CHANNEL_WIDTH / 2
slot = s3d.extrude("opening tool", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT, chamfer=CHAMFER_SIZE), TOTAL_HEIGHT - WALL_THICKNESS + WALL_THICKNESS)
slot = s3d.at(slot, x=slot_center_x, z=WALL_THICKNESS)
s3d.cut(base, slot)