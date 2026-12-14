import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 5.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 8.0
RIB_OUTER_RADIUS = 22.0
RIB_INNER_RADIUS = 18.0
RIB_HEIGHT = 4.0
HOLE_RADIUS = 5.0
HOLE_OFFSET_X = 30.0
CHAMFER_DIST = 0.8
POCKET_WIDTH = 20.0
POCKET_HEIGHT = 15.0
POCKET_DEPTH = 2.5

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, chamfer=CHAMFER_DIST), PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=PLATE_THICKNESS)
rib = s3d.at(s3d.extrude("Rib", s3d.circle(RIB_OUTER_RADIUS * 2), RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.cut(rib, s3d.at(s3d.cylinder("Rib opening", RIB_INNER_RADIUS * 2, RIB_HEIGHT), z=PLATE_THICKNESS))
s3d.join(plate, boss, rib)
s3d.hole(plate, HOLE_RADIUS * 2, depth=PLATE_THICKNESS + RIB_HEIGHT + BOSS_HEIGHT, on=[(-HOLE_OFFSET_X, 0), (HOLE_OFFSET_X, 0)])
pocket_tool = s3d.at(s3d.extrude("Pocket tool", s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), POCKET_DEPTH), z=0)
s3d.cut(plate, pocket_tool)