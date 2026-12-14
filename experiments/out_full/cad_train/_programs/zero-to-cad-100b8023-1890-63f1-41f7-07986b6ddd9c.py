import sand3d as s3d

DIAMETER = 79.92
THICKNESS = 10
HOLE_D = 4
HOLE_RADIUS = 37
RECESS_D = 58
RECESS_DEPTH = 5
BOSS_D = 40
BOSS_HEIGHT = 4

plate = s3d.cylinder("flange", DIAMETER, THICKNESS)
s3d.hole(plate, HOLE_D, on=s3d.ring(8, HOLE_RADIUS))
s3d.pocket(plate, s3d.circle(RECESS_D), depth=RECESS_DEPTH, on=plate.face("top"))
boss = s3d.at(s3d.cylinder("center boss", BOSS_D, BOSS_HEIGHT), z=THICKNESS - RECESS_DEPTH)
s3d.join(plate, boss)