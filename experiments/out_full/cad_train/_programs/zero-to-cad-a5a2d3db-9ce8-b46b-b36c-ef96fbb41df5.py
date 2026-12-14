import sand3d as s3d

BASE_WIDTH = 80.0
BASE_LENGTH = 60.0
BASE_THICKNESS = 6.0
WALL_THICKNESS = 2.0
CENTRAL_BOSS_DIAMETER = 30.0
CENTRAL_BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_RADIUS = 25.0
TOP_FILLET_RADIUS = 4.0
BOTTOM_CHAMFER = 0.8

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_LENGTH), BASE_THICKNESS)
s3d.chamfer(base, BOTTOM_CHAMFER, edges="bottom")
s3d.pocket(base, s3d.rect(BASE_WIDTH / 3, WALL_THICKNESS), depth=BASE_THICKNESS + BOTTOM_CHAMFER, on=base.face("top").move(y=BASE_LENGTH / 2 - WALL_THICKNESS / 2))
s3d.hole(base, BASE_WIDTH / 3, depth=BASE_THICKNESS + BOTTOM_CHAMFER, on=base.face("top").move(y=-BASE_LENGTH / 4))

boss = s3d.cylinder("boss", CENTRAL_BOSS_DIAMETER, CENTRAL_BOSS_HEIGHT)
boss = s3d.fillet(boss, TOP_FILLET_RADIUS, edges="top")
boss = s3d.at(boss, z=BASE_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(6, HOLE_OFFSET_RADIUS), depth=BASE_THICKNESS + CENTRAL_BOSS_HEIGHT)