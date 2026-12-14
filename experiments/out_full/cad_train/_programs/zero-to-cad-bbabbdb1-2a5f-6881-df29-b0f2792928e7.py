import sand3d as s3d

LID_LENGTH = 80
LID_WIDTH = 60
LID_THICKNESS = 8
CHAMFER_SIZE = 1
BOSS_DIAMETER = 30
BOSS_HEIGHT = 12
MOUNT_HOLE_DIAMETER = 5
MOUNT_OFFSET = 20
RIM_WIDTH = 5
RIM_HEIGHT = 2
RIB_WIDTH = 2
RIB_HEIGHT = 4
RIB_SPACING = 15

base = s3d.extrude("base", s3d.rect(LID_LENGTH, LID_WIDTH, chamfer=CHAMFER_SIZE), LID_THICKNESS)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(base, boss)

rim = s3d.extrude("rim", s3d.rect(LID_LENGTH, LID_WIDTH), RIM_HEIGHT, on=base.face("top"))
s3d.pocket(rim, s3d.rect(LID_LENGTH - 2 * RIM_WIDTH, LID_WIDTH - 2 * RIM_WIDTH), depth=RIM_HEIGHT + CHAMFER_SIZE, on=rim.face("top"))
s3d.join(base, rim)

rib_span_x = LID_LENGTH - 2 * RIM_WIDTH
rib_span_y = LID_WIDTH - 2 * RIM_WIDTH
vertical_ribs = s3d.at(s3d.box("vertical rib", RIB_WIDTH, rib_span_y, RIB_HEIGHT), z=LID_THICKNESS)
vertical_ribs = s3d.at(vertical_ribs, on=s3d.grid(5, 1, RIB_SPACING))
horizontal_ribs = s3d.at(s3d.box("horizontal rib", rib_span_x, RIB_WIDTH, RIB_HEIGHT), z=LID_THICKNESS)
horizontal_ribs = s3d.at(horizontal_ribs, on=s3d.grid(1, 5, 0, RIB_SPACING))
s3d.join(base, vertical_ribs, horizontal_ribs)

s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_OFFSET, 2 * MOUNT_OFFSET))