import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
POCKET_LENGTH = 60.0
POCKET_WIDTH = 40.0
BOSS_LENGTH = 40.0
BOSS_WIDTH = 30.0
BOSS_CORNER_RADIUS = 3.0
BOSS_HEIGHT = 6.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 5.0
SLOT_OFFSET_X = 35.0
SLOT_OFFSET_Y = 25.0
CHAMFER_DISTANCE = 1.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 2.0
RIB_LENGTH = 70.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=PLATE_THICKNESS, on=[s3d.Frame((SLOT_OFFSET_X, 0, 0)), s3d.Frame((-SLOT_OFFSET_X, 0, 0)), s3d.Frame((0, SLOT_OFFSET_Y, 0)), s3d.Frame((0, -SLOT_OFFSET_Y, 0))])
rib_x = s3d.at(s3d.extrude("longitudinal rib", s3d.rect(RIB_LENGTH, RIB_THICKNESS), RIB_HEIGHT), z=PLATE_THICKNESS)
rib_y = s3d.at(s3d.extrude("transverse rib", s3d.rect(RIB_THICKNESS, RIB_LENGTH), RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, rib_x, rib_y)
boss = s3d.at(s3d.extrude("boss", s3d.rect(BOSS_LENGTH, BOSS_WIDTH, r=BOSS_CORNER_RADIUS), BOSS_HEIGHT), z=PLATE_THICKNESS + RIB_HEIGHT)
s3d.join(plate, boss)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side")