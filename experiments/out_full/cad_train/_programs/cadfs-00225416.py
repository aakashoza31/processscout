import sand3d as s3d

PLATE_LENGTH = 100
PLATE_WIDTH = 50
PLATE_DEPTH = 15
BOSS_DEPTH = 10
BOSS_POSITIONS = [-27, -11.75, 6, 26.75]
BOSS_RADII = [1.75, 2.75, 1.75, 2.25]

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_DEPTH)

def boss(x, r):
    return s3d.at(s3d.extrude("Boss", s3d.circle(2 * r), BOSS_DEPTH), x=x, z=PLATE_DEPTH)

s3d.join(plate, [boss(x, r) for x, r in zip(BOSS_POSITIONS, BOSS_RADII)])