import sand3d as s3d

CENTRAL_RADIUS = 35.0
END_RADIUS = 17.5
CENTRAL_HOLE_RADIUS = 17.5
END_HOLE_RADIUS = 10.0
END_OFFSET = 107.5
FULL_DEPTH = 40.0
ARM_DEPTH = 25.0
INNER_X = 5.7
INNER_Y = 34.53
OUTER_X = 110.35
OUTER_Y = 17.27
NOTCH_HALF_WIDTH = 22.5
NOTCH_HALF_HEIGHT = 5.0

body = s3d.cylinder("CentralBoss", 2 * CENTRAL_RADIUS, FULL_DEPTH)
left_boss = s3d.at(s3d.cylinder("LeftEndBoss", 2 * END_RADIUS, FULL_DEPTH), x=-END_OFFSET)
right_boss = s3d.at(s3d.cylinder("RightEndBoss", 2 * END_RADIUS, FULL_DEPTH), x=END_OFFSET)
left_arm = s3d.extrude("LeftArm", s3d.poly([(-INNER_X, INNER_Y), (-OUTER_X, OUTER_Y), (-OUTER_X, -OUTER_Y), (-INNER_X, -INNER_Y)]), ARM_DEPTH)
right_arm = s3d.extrude("RightArm", s3d.poly([(INNER_X, INNER_Y), (OUTER_X, OUTER_Y), (OUTER_X, -OUTER_Y), (INNER_X, -INNER_Y)]), ARM_DEPTH)
s3d.join(body, left_boss, right_boss, left_arm, right_arm)
s3d.hole(body, 2 * END_HOLE_RADIUS, on=[(-END_OFFSET, 0), (END_OFFSET, 0)])
s3d.hole(body, 2 * CENTRAL_HOLE_RADIUS)
notch = s3d.at(s3d.extrude("CentralNotch", s3d.rect(2 * NOTCH_HALF_WIDTH, 2 * NOTCH_HALF_HEIGHT), FULL_DEPTH + 2), z=-1)
s3d.cut(body, notch)