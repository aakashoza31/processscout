import sand3d as s3d

LENGTH = 93.98
HALF_WIDTH = 33.43
HEIGHT = 25.0
FILLET_RADIUS = 5.0
BOSS_X = -30.0
BOSS_RADIUS = 15.65
BOSS_HEIGHT = 25.0
HOLE_RADIUS = 7.5
HOLE_Z = 10.2
WALL_THICKNESS = 3.0
WALL_HALF_WIDTH = 25.0
WALL_HEIGHT = 25.0

base = s3d.extrude("Base", s3d.rect(2 * HALF_WIDTH, HEIGHT, r=FILLET_RADIUS), LENGTH, on=s3d.Frame((-LENGTH / 2, 0, HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1)))
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), x=BOSS_X + LENGTH / 2, z=HEIGHT)
wall = s3d.at(s3d.box("RearWall", WALL_THICKNESS, 2 * WALL_HALF_WIDTH, WALL_HEIGHT), x=-LENGTH / 2 + WALL_THICKNESS / 2, z=HEIGHT)
s3d.join(base, boss, wall)
s3d.hole(base, 2 * HOLE_RADIUS, on=s3d.Frame((-LENGTH / 2, 0, HOLE_Z), normal=(1, 0, 0), up=(0, 0, 1)))