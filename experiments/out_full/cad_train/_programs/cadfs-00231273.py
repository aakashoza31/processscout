import sand3d as s3d

MAIN_RADIUS = 20
MAIN_LENGTH = 1010
COLLAR_OUTER_RADIUS = 32.5
COLLAR_INNER_RADIUS = 25
COLLAR_OUTER_LENGTH = 15
COLLAR_INNER_LENGTH = 50
LEFT_BOSS_WIDTH = 40
LEFT_BOSS_DEPTH = 30
CROSS_HOLE_RADIUS = 11
CROSS_HOLE_LENGTH = 60

shaft = s3d.at(s3d.cylinder("shaft", MAIN_RADIUS * 2, MAIN_LENGTH), x=-522.5, y=0, z=20, ry=90)
boss = s3d.at(s3d.box("left boss", LEFT_BOSS_DEPTH, LEFT_BOSS_WIDTH, LEFT_BOSS_WIDTH), x=-537.5, y=0, z=0)
s3d.join(shaft, boss)
outer_collar = s3d.at(s3d.cylinder("outer collar", COLLAR_OUTER_RADIUS * 2, COLLAR_OUTER_LENGTH), x=487.5, y=0, z=20, ry=90)
s3d.join(shaft, outer_collar)
inner_extension = s3d.at(s3d.cylinder("inner extension", COLLAR_INNER_RADIUS * 2, COLLAR_INNER_LENGTH), x=502.5, y=0, z=20, ry=90)
s3d.join(shaft, inner_extension)
s3d.hole(shaft, CROSS_HOLE_RADIUS * 2, on=s3d.Frame(origin=(-507.5, 0, 20), normal=(0, 1, 0)))
s3d.hole(shaft, CROSS_HOLE_RADIUS * 2, on=s3d.Frame(origin=(-507.5, 0, 20), normal=(0, 0, 1)))