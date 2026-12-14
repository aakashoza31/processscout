import sand3d as s3d

LEG_LENGTH = 60.0
LEG_WIDTH = 40.0
THICKNESS = 8.0
BOSS_RADIUS = 5.0
BOSS_EXTRA = 10.0
SCREW_CLEARANCE = 5.0
TAP_DEPTH = 6.0

BOSS_HEIGHT = LEG_LENGTH + LEG_WIDTH + BOSS_EXTRA
HOLE_LENGTH = BOSS_HEIGHT + 2 * THICKNESS
X1 = LEG_LENGTH * 0.3
X2 = LEG_LENGTH * 0.6

plate = s3d.at(s3d.extrude("outer_leg", s3d.circle(2 * LEG_LENGTH), THICKNESS), y=25, z=5)
upright = s3d.at(s3d.cylinder("inner_leg", 2 * THICKNESS, LEG_WIDTH - THICKNESS), y=25, z=13)
s3d.join(plate, upright)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), rx=90, y=25, z=5)
s3d.join(plate, boss)
s3d.hole(plate, SCREW_CLEARANCE, depth=HOLE_LENGTH, on=s3d.Frame((X1, 25, 5), normal=(0, 1, 0)))
s3d.hole(plate, SCREW_CLEARANCE, depth=HOLE_LENGTH, on=s3d.Frame((X2, 25, 5), normal=(0, 1, 0)))