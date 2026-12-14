import sand3d as s3d

BAR_LENGTH = 110
BAR_HEIGHT = 40
BAR_DEPTH = 25
BOSS_RADIUS = 12.5
BOSS_LENGTH = 24.5
BOSS_X = -5
HOLE_RADIUS = 5
HOLE_DEPTH = 25
HOLE_Y_OFFSET = 10

body = s3d.box("Body", BAR_LENGTH, BAR_HEIGHT, BAR_DEPTH)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_LENGTH), x=BOSS_X, z=BAR_DEPTH)
s3d.join(body, boss)
side_holes = [s3d.Frame((-BAR_LENGTH / 2, y, BAR_DEPTH / 2), normal=(-1, 0, 0), up=(0, 0, 1)) for y in (HOLE_Y_OFFSET, -HOLE_Y_OFFSET)]
s3d.hole(body, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=side_holes)