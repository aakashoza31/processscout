import sand3d as s3d

CLAMP_LENGTH = 80.0
CLAMP_WIDTH = 30.0
CLAMP_THICKNESS = 10.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = 8.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
RIB_LENGTH = 50.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 8.0
CHAMFER_DISTANCE = 0.8
RELIEF_WIDTH = 15.0
RELIEF_HEIGHT = 10.0
RELIEF_DEPTH = 3.0
SIDE_SLOT_WIDTH = 4.0
SIDE_SLOT_DEPTH = 5.0

body = s3d.extrude("ClampBody", s3d.rect(CLAMP_LENGTH, CLAMP_WIDTH, chamfer=CHAMFER_DISTANCE), CLAMP_THICKNESS)
overrun = CHAMFER_DISTANCE / 10
slot_y = CLAMP_WIDTH / 2 - SLOT_WIDTH / 2
slot = s3d.at(s3d.box("CentralSlotCutter", SLOT_DEPTH, SLOT_WIDTH + overrun, SLOT_DEPTH + overrun), y=slot_y + overrun / 2, z=CLAMP_THICKNESS - SLOT_DEPTH)
s3d.cut(body, slot)
relief_y = -CLAMP_WIDTH / 2 + RELIEF_HEIGHT / 2 + 2
relief = s3d.at(s3d.box("ReliefCutter", RELIEF_WIDTH, RELIEF_HEIGHT, RELIEF_DEPTH + overrun), y=relief_y, z=CLAMP_THICKNESS - RELIEF_DEPTH)
s3d.cut(body, relief)
side_slot = s3d.at(s3d.box("SideSlotCutter", RIB_LENGTH, SIDE_SLOT_DEPTH + overrun, SIDE_SLOT_WIDTH), y=-CLAMP_WIDTH / 2, z=(CLAMP_THICKNESS - SIDE_SLOT_WIDTH) / 2)
s3d.cut(body, side_slot)
rib = s3d.at(s3d.box("ReinforcingRib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=CLAMP_THICKNESS)
s3d.join(body, rib)
hole_x = -CLAMP_LENGTH / 2 + 20
s3d.hole(body, HOLE_DIAMETER, on=(hole_x, 0), depth=HOLE_DEPTH)