import sand3d as s3d

WIDTH = 80.0
DEPTH = 40.0
THICKNESS = 8.0
POCKET_WIDTH = 50.0
POCKET_DEPTH = 20.0
POCKET_OFFSET = 5.0
POCKET_HEIGHT = 4.0
BOSS_WIDTH = 30.0
BOSS_DEPTH = 15.0
BOSS_HEIGHT = 2.0
HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 7.0
CBORE_DEPTH = 5.0
HOLE_X_OFFSET = 20.0
HOLE_Y_OFFSET = 0.0
FILLET_RADIUS = 1.5
CHAMFER_DISTANCE = 0.5

plate = s3d.box("base", WIDTH, DEPTH, THICKNESS)
boss = s3d.at(s3d.box("boss", BOSS_WIDTH, BOSS_DEPTH, BOSS_HEIGHT), z=THICKNESS)
s3d.join(plate, boss)
cutter_depth = POCKET_HEIGHT + THICKNESS + BOSS_HEIGHT
pocket = s3d.at(s3d.box("pocket tool", POCKET_WIDTH, POCKET_DEPTH, cutter_depth), y=POCKET_OFFSET, z=THICKNESS + BOSS_HEIGHT - cutter_depth)
s3d.cut(plate, pocket)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top", angle=40)
