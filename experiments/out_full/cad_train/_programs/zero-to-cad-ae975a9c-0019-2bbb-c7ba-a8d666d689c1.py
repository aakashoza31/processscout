import sand3d as s3d

RADIUS = 10
EXTRUDE_HEIGHT = 5
ARRAY_RADIUS = 6
START_ANGLE = 0
SWEEP_ANGLE = 360
BOX_COUNT = 12
BOX_WIDTH = 1
BOX_DEPTH = 2
BOX_HEIGHT = 5

result = s3d.cylinder("result", RADIUS * 2, EXTRUDE_HEIGHT)
boxes = s3d.at(s3d.box("box", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT), on=s3d.ring(BOX_COUNT, ARRAY_RADIUS, start=START_ANGLE, angle=SWEEP_ANGLE), z=EXTRUDE_HEIGHT - BOX_HEIGHT / 2)
s3d.join(result, boxes)