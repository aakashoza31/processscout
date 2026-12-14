import sand3d as s3d

OUTER_DIA = 80.0
WALL_THK = 5.0
INNER_DIA = OUTER_DIA - 2 * WALL_THK
HEIGHT = 60.0
RIB_THK = 3.0
RIB_HEIGHT = 40.0
BOLT_HOLE_DIA = 10.0
BASE_CHAMFER = 2.0
SIDE_SLOT_WIDTH = 12.0
SIDE_SLOT_LENGTH = 30.0

housing = s3d.tube("housing", OUTER_DIA, INNER_DIA, HEIGHT)
rib = s3d.tube("rib", INNER_DIA, INNER_DIA - 2 * RIB_THK, RIB_HEIGHT)
s3d.join(housing, rib)
slot = s3d.box("side_slot", SIDE_SLOT_WIDTH, WALL_THK + 0.01, SIDE_SLOT_LENGTH)
s3d.at(slot, x=OUTER_DIA / 2 - WALL_THK / 2, y=0, z=(HEIGHT - SIDE_SLOT_LENGTH) / 2)
s3d.cut(housing, slot)
s3d.chamfer(housing, BASE_CHAMFER, edges="bottom")