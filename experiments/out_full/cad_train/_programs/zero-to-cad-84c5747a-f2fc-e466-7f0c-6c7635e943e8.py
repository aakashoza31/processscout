import sand3d as s3d
OUTER_DIAMETER = 80.0
BASE_THICKNESS = 5.0
SHOULDER_RADIUS = 30.0
SHOULDER_HEIGHT = 8.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 4.0
HEX_DIAMETER = 6.0
CHAMFER_SIZE = 0.4
base = s3d.cylinder("base", OUTER_DIAMETER, BASE_THICKNESS)
shoulder = s3d.at(s3d.cylinder("shoulder", SHOULDER_RADIUS * 2, SHOULDER_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, shoulder)
cutters = s3d.at(s3d.extrude("hex cutter", s3d.polygon(6, HEX_DIAMETER), BASE_THICKNESS + SHOULDER_HEIGHT), on=s3d.ring(24, 25))
s3d.cut(base, cutters)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=BASE_THICKNESS + SHOULDER_HEIGHT)
s3d.chamfer(boss, CHAMFER_SIZE, edges="top")
s3d.join(base, boss)