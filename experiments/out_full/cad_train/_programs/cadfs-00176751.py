import sand3d as s3d

PLATE_WIDTH = 130
PLATE_HEIGHT = 50
PLATE_DEPTH = 5
BOSS_DEPTH = 10


def boss(radius, x):
    return s3d.at(s3d.cylinder("Boss", radius * 2, BOSS_DEPTH), x=x, z=PLATE_DEPTH)


part = s3d.box("Part", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
s3d.join(part, boss(7.5, -33), boss(5, 6.75), boss(4, 33.75), boss(2.5, 52.5))