import sand3d as s3d

ARRAY_RADIUS = 4
START_ANGLE = 0
ARRAY_ANGLE = 360
ARRAY_COUNT = 10
CIRCLE_RADIUS = 2
EXTRUDE_HEIGHT = 5

cylinders = s3d.at(s3d.cylinder("cylinder", CIRCLE_RADIUS * 2, EXTRUDE_HEIGHT), on=s3d.ring(ARRAY_COUNT, ARRAY_RADIUS, start=START_ANGLE, angle=ARRAY_ANGLE))
result = s3d.join(cylinders[0], *cylinders[1:])