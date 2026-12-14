import sand3d as s3d

PLATE_RADIUS = 45.0
PLATE_THICKNESS = 8.0
BOSS_RADIUS = 15.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 8.0
COUNTERSINK_DIAMETER = HOLE_DIAMETER * 1.5
COUNTERSINK_ANGLE = 90.0
HOLE_OFFSET_RADIUS = PLATE_RADIUS - 12.0
CHAMFER_DIM = 2.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0

part = s3d.at(s3d.cylinder("plate", PLATE_RADIUS * 2, PLATE_THICKNESS), z=RIB_HEIGHT)
boss_side_height = BOSS_HEIGHT - CHAMFER_DIM
boss_side = s3d.at(s3d.cylinder("boss side", BOSS_RADIUS * 2, boss_side_height), z=RIB_HEIGHT + PLATE_THICKNESS)
boss_top = s3d.at(s3d.cone("boss chamfer", BOSS_RADIUS * 2, CHAMFER_DIM, d2=(BOSS_RADIUS - CHAMFER_DIM) * 2), z=RIB_HEIGHT + PLATE_THICKNESS + boss_side_height)
s3d.join(part, boss_side, boss_top)
rib_length = PLATE_RADIUS * 2
rib_x = s3d.box("horizontal rib", rib_length, RIB_WIDTH, RIB_HEIGHT)
rib_y = s3d.box("vertical rib", RIB_WIDTH, rib_length, RIB_HEIGHT)
s3d.join(part, rib_x, rib_y)
s3d.hole(part, HOLE_DIAMETER, on=s3d.ring(4, HOLE_OFFSET_RADIUS).move(z=RIB_HEIGHT + PLATE_THICKNESS), depth=PLATE_THICKNESS)
