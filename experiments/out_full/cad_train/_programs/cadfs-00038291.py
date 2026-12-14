import sand3d as s3d

OUTER_RADIUS = 28.7
INNER_RADIUS = 26.7
HEIGHT = 18.0
LOOP_OUTER_RADIUS = 8.5
LOOP_INNER_RADIUS = 6.5
LOOP_Y = 26.0
LOOP_HEIGHT = 2.0
SLOT_HALF_WIDTH = 3.5
SLOT_Y0 = 22.0
SLOT_Y1 = 26.0

body = s3d.cylinder("ring", 2 * OUTER_RADIUS, HEIGHT)
s3d.hole(body, 2 * INNER_RADIUS)
loop = s3d.cylinder("loop", 2 * LOOP_OUTER_RADIUS, LOOP_HEIGHT)
s3d.hole(loop, 2 * LOOP_INNER_RADIUS)
s3d.at(loop, y=LOOP_Y)
s3d.join(body, loop)