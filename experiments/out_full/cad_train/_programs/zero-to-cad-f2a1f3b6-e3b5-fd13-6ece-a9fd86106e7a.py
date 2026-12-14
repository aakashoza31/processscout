import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 40.0
PLATE_THICKNESS = 4.0
EDGE_FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 0.5
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 6.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 1.5
RIB_DEPTH = 2.0
RIB_OFFSET = 5.0

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=EDGE_FILLET_RADIUS), PLATE_THICKNESS)
boss = s3d.extrude("boss", s3d.circle(BOSS_DIAMETER), BOSS_HEIGHT - CHAMFER_DISTANCE, on=plate.face("top"))
boss_cap = s3d.extrude("boss_cap", s3d.circle(BOSS_DIAMETER - 2 * CHAMFER_DISTANCE), CHAMFER_DISTANCE, taper=45, on=plate.face("top").offset(BOSS_HEIGHT - CHAMFER_DISTANCE))
s3d.join(plate, boss, boss_cap)
cutter = s3d.extrude("rib_pocket_tool", s3d.rect(RIB_WIDTH, RIB_THICKNESS), RIB_DEPTH + PLATE_THICKNESS / 2)
s3d.cut(plate, s3d.at(cutter, x=-(PLATE_WIDTH / 2 - RIB_OFFSET), z=PLATE_THICKNESS - RIB_DEPTH), s3d.at(s3d.copy(cutter), x=PLATE_WIDTH / 2 - RIB_OFFSET, z=PLATE_THICKNESS - RIB_DEPTH), s3d.at(s3d.copy(cutter), x=0, y=-(PLATE_HEIGHT / 2 - RIB_OFFSET), z=PLATE_THICKNESS - RIB_DEPTH), s3d.at(s3d.copy(cutter), x=0, y=PLATE_HEIGHT / 2 - RIB_OFFSET, z=PLATE_THICKNESS - RIB_DEPTH))