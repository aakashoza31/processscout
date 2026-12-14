import sand3d as s3d

ARRAY_RADIUS = 6
START_ANGLE = 0
SWEEP_ANGLE = 360
COUNT = 20
CIRCLE_RADIUS = 2
EXTRUDE_HEIGHT = 5
SEGMENTS = 64

cylinders = s3d.at(s3d.cylinder("cylinder", CIRCLE_RADIUS * 2, EXTRUDE_HEIGHT), on=s3d.ring(COUNT, ARRAY_RADIUS, start=START_ANGLE, angle=SWEEP_ANGLE))
result = s3d.join(cylinders[0], *cylinders[1:])