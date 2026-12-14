import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 10.0
BOSS_SIZE = 30.0
BOSS_HEIGHT = 10.0
CHAMFER_DISTANCE = 0.4
RIB_HEIGHT = 3.0
RIB_WIDTH = 5.0
CENTER_HOLE_DIAMETER = 4.0
EDGE_CHAMFER = 0.5

plate = s3d.at(s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=EDGE_CHAMFER), PLATE_THICKNESS), x=-RIB_WIDTH / 4)
rib_profile = s3d.rect(RIB_WIDTH, PLATE_LENGTH, chamfer=EDGE_CHAMFER)
ribs = s3d.at(s3d.extrude("rib", rib_profile, RIB_HEIGHT), on=[s3d.Frame((-RIB_WIDTH / 4, 0, 0)), s3d.Frame((PLATE_LENGTH / 2 - RIB_WIDTH / 4, 0, 0))])
s3d.join(plate, ribs)
boss = s3d.extrude("boss", s3d.rect(BOSS_SIZE, BOSS_SIZE, chamfer=EDGE_CHAMFER), BOSS_HEIGHT - CHAMFER_DISTANCE, on=plate.face("top"))
boss_bevel = s3d.extrude("boss bevel", s3d.rect(BOSS_SIZE - 2 * CHAMFER_DISTANCE, BOSS_SIZE - 2 * CHAMFER_DISTANCE, chamfer=EDGE_CHAMFER), CHAMFER_DISTANCE, on=plate.face("top").offset(BOSS_HEIGHT - CHAMFER_DISTANCE))
s3d.join(plate, boss, boss_bevel)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET).move(x=-RIB_WIDTH / 4))
s3d.hole(plate, CENTER_HOLE_DIAMETER, on=s3d.Frame((-RIB_WIDTH / 4, 0, 0)))