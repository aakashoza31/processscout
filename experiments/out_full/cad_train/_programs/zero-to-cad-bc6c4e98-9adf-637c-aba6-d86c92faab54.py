import sand3d as s3d

WIDTH = 80.0
DEPTH = 50.0
THICKNESS = 8.0
BOSS_RADIUS = 15.0
BOSS_HEIGHT = 10.0
HOLE_OFFSET = 25.0
HOLE_DIAMETER = 5.0
CBORE_DIAMETER = 8.0
CBORE_DEPTH = 5.0
CHAMFER = 0.8

part = s3d.box("part", WIDTH, DEPTH, THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=THICKNESS)
s3d.chamfer(boss, CHAMFER, edges="top", angle=30)
s3d.join(part, boss)
s3d.hole(part, HOLE_DIAMETER, cbore=(CBORE_DIAMETER, CBORE_DEPTH), on=[(-HOLE_OFFSET, 0), (HOLE_OFFSET, 0)])