import sand3d as s3d

FLANGE_RADIUS = 50
FLANGE_THICKNESS = 15
BOSS_RADIUS = 25
BOSS_HEIGHT = 75
BOLT_CIRCLE_RADIUS = 35
HOLE_RADIUS = 6
HOLE_COUNT = 6
SEGMENT_COUNT = 96

flange = s3d.cylinder("Flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=FLANGE_THICKNESS)
part = s3d.join(flange, boss)
s3d.hole(part, HOLE_RADIUS * 2, on=s3d.ring(HOLE_COUNT, BOLT_CIRCLE_RADIUS, start=90))