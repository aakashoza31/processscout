import sand3d as s3d

PLATE_WIDTH = 70.0
PLATE_DEPTH = 30.0
PLATE_HEIGHT = 5.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 8.0
HOLE_CLEARANCE_DIA = 4.0
HOLE_OFFSET = 20.0
CHAMFER_DIST = 1.0
RIB_WIDTH = 5.0
RIB_DEPTH = 2.0

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=CHAMFER_DIST), PLATE_HEIGHT)
s3d.hole(plate, HOLE_CLEARANCE_DIA, on=s3d.grid(2, 1, 2 * HOLE_OFFSET))

pocket_tool = s3d.extrude("side pocket", s3d.rect(RIB_WIDTH, RIB_DEPTH), RIB_DEPTH)
pocket_tool = s3d.at(pocket_tool, z=PLATE_HEIGHT / 2 - RIB_DEPTH / 2)
s3d.cut(plate, s3d.at(s3d.copy(pocket_tool), y=PLATE_DEPTH / 2 - RIB_DEPTH / 2), s3d.at(s3d.copy(pocket_tool), y=-(PLATE_DEPTH / 2 - RIB_DEPTH / 2)))
s3d.delete(pocket_tool)

boss_straight_height = BOSS_HEIGHT - CHAMFER_DIST / 2
boss_straight = s3d.at(s3d.cylinder("boss straight", BOSS_DIAMETER, boss_straight_height), z=PLATE_HEIGHT)
boss_top = s3d.at(s3d.cone("boss chamfer", BOSS_DIAMETER, CHAMFER_DIST / 2, d2=BOSS_DIAMETER - CHAMFER_DIST), z=PLATE_HEIGHT + boss_straight_height)
s3d.join(plate, boss_straight, boss_top)