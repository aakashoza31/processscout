import sand3d as s3d

PLATE_THICKNESS = 1.7
BOSS_HEIGHT = 2.0
BOSS_RADIUS = 3.35
BOSS_RECESS_RADIUS = 2.5
BOSS_RECESS_DEPTH = 2.0
CENTER_HOLE_RADIUS = 1.1
ARM_HALF_WIDTH = 2.5
LEFT_END_X = -11.0
LEFT_END_HALF_WIDTH = 2.13
LEFT_BOSS_X = -2.23
RIGHT_BOSS_X = 2.23
RIGHT_END_CENTER_X = 13.92
RIGHT_END_RADIUS = 2.0
SMALL_HOLE_RADIUS = 0.6

plate = s3d.extrude("Plate", s3d.circle(BOSS_RADIUS * 2), PLATE_THICKNESS)
left_arm = s3d.extrude("Left arm", s3d.poly([
    (LEFT_BOSS_X, ARM_HALF_WIDTH),
    (LEFT_END_X, LEFT_END_HALF_WIDTH),
    (LEFT_END_X, -LEFT_END_HALF_WIDTH),
    (LEFT_BOSS_X, -ARM_HALF_WIDTH),
]), PLATE_THICKNESS)
right_arm = s3d.extrude("Right arm", s3d.poly([
    (RIGHT_BOSS_X, ARM_HALF_WIDTH),
    (RIGHT_END_CENTER_X, ARM_HALF_WIDTH),
    s3d.arc(center=(RIGHT_END_CENTER_X, 0), r=RIGHT_END_RADIUS, start=90, end=-90),
    (RIGHT_BOSS_X, -ARM_HALF_WIDTH),
]), PLATE_THICKNESS)
s3d.join(plate, left_arm, right_arm)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, SMALL_HOLE_RADIUS * 2, depth=PLATE_THICKNESS, on=s3d.grid(4, 1, 2).move(x=-7))
s3d.hole(plate, SMALL_HOLE_RADIUS * 2, depth=PLATE_THICKNESS, on=s3d.grid(6, 1, 2).move(x=9))
s3d.hole(plate, CENTER_HOLE_RADIUS * 2, depth=PLATE_THICKNESS + BOSS_HEIGHT, on=(0, 0))
s3d.pocket(plate, s3d.circle(BOSS_RECESS_RADIUS * 2), depth=BOSS_RECESS_DEPTH, on=plate.face("top"))
s3d.pocket(plate, s3d.circle(BOSS_RECESS_RADIUS * 2), depth=1.0, on=plate.face("bottom"))