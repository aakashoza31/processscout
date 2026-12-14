import sand3d as s3d

LEG_WIDTH = 50.0
LEG_HEIGHT = 70.0
THICKNESS = 10.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 20.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 15.0
CHAMFER = 2.0

BASE_HEIGHT = THICKNESS
POST_HEIGHT = LEG_HEIGHT - THICKNESS
POST_RADIUS = THICKNESS
BOSS_CENTER_X = BOSS_HEIGHT / 2

model = s3d.cylinder("LBracketRevolve", 2 * LEG_WIDTH, BASE_HEIGHT)
post = s3d.at(s3d.cylinder("post", 2 * POST_RADIUS, POST_HEIGHT), z=BASE_HEIGHT)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), x=0, rz=0, ry=90)
model = s3d.join(model, post, boss)
s3d.chamfer(model, CHAMFER, edges="all")
s3d.hole(model, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[s3d.Frame((POST_RADIUS, -LEG_HEIGHT * 0.25, LEG_HEIGHT * 0.25), normal=(1, 0, 0)), s3d.Frame((POST_RADIUS, 0, LEG_HEIGHT * 0.5), normal=(1, 0, 0)), s3d.Frame((POST_RADIUS, LEG_HEIGHT * 0.25, LEG_HEIGHT * 0.75), normal=(1, 0, 0))])