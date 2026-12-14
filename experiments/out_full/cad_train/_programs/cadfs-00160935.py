import sand3d as s3d

FLANGE_WIDTH = 62
FLANGE_THICKNESS = 2.54
BOSS_RADIUS = 25.67
BOSS_HEIGHT = 36.4
HOLE_RADIUS = 3.5
HOLE_OFFSET = 23.33

flange = s3d.box("Flange", FLANGE_WIDTH, FLANGE_WIDTH, FLANGE_THICKNESS)
s3d.hole(flange, HOLE_RADIUS * 2, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=0)
s3d.join(flange, boss)