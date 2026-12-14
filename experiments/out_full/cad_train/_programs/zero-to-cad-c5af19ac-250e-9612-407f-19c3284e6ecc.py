import sand3d as s3d

OUTER_RADIUS = 30.0
HEIGHT = 10.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 6.0
FILLET = 1.0
CHAMFER = 0.5
HOLE_DIAMETER = 4.0
HOLE_OFFSET_RADIUS = 22.0
HOLE_COUNT = 6

base = s3d.extrude("Hexagonal base", s3d.polygon(6, 2 * OUTER_RADIUS), HEIGHT)
s3d.fillet(base, FILLET, edges="side")
s3d.chamfer(base, CHAMFER, edges="top")
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_OFFSET_RADIUS))
boss = s3d.at(s3d.cylinder("Central boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=HEIGHT)