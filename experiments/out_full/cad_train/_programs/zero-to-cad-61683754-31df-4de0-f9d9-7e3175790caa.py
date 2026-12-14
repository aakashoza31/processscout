import sand3d as s3d

OUTER_DIAMETER = 70
FLANGE_DIAMETER = 100
BODY_LENGTH = 20
FLANGE_THICKNESS = 5
WALL_THICKNESS = 3
HOLE_DIAMETER = 8
HOLE_COUNT = 20
FILLET_RADIUS = 0.5
BOSS_DIAMETER = 30
BOSS_HEIGHT = 10

body = s3d.cylinder("body", OUTER_DIAMETER, BODY_LENGTH)
flange = s3d.at(s3d.cylinder("flange", FLANGE_DIAMETER, FLANGE_THICKNESS), z=BODY_LENGTH)
s3d.fillet(flange, FILLET_RADIUS, edges="top bottom")
s3d.join(body, flange)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=(BODY_LENGTH - BOSS_HEIGHT) / 2)
s3d.join(body, boss)
r_center = OUTER_DIAMETER / 2 - WALL_THICKNESS / 2
side_plane = s3d.Frame((0, r_center, 0), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, r_center, on=side_plane))