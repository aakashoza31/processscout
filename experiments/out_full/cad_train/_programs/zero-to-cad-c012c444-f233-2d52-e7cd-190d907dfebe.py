import sand3d as s3d

LENGTH = 80
DEPTH = 60
THICKNESS = 8
ARM_WIDTH = 12
BOSS_DIAMETER = 17
HOLE_DIAMETER = 5

base = s3d.extrude("L arm", s3d.poly([(-40, 18), (28, 18), (28, -30), (40, -30), (40, 30), (-40, 30)]), THICKNESS)
boss = s3d.at(s3d.cylinder("round boss", BOSS_DIAMETER, 6), x=-31, y=22, z=THICKNESS)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, on=(-4, 24))