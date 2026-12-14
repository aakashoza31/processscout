import sand3d as s3d
KNOB_RADIUS = 30.0
KNOB_HEIGHT = 20.0
RIDGE_HEIGHT = 4.0
RIDGE_THICKNESS = 2.0
KNURL_DIAMETER = 1.0
KNURL_DEPTH = 1.5
KNURL_COUNT = 24
TAP_DIAMETER = 4.0
CHAMFER_SIZE = 0.8

knob = s3d.cylinder("Knob", KNOB_RADIUS * 2, KNOB_HEIGHT)
ridge = s3d.tube("Ridge", (KNOB_RADIUS + RIDGE_THICKNESS) * 2, KNOB_RADIUS * 2, RIDGE_HEIGHT)
ridge = s3d.at(ridge, z=(KNOB_HEIGHT - RIDGE_HEIGHT) / 2)
s3d.join(knob, ridge)
s3d.hole(knob, TAP_DIAMETER)
s3d.hole(knob, KNURL_DIAMETER, depth=KNURL_DEPTH, on=s3d.ring(KNURL_COUNT, KNOB_RADIUS - KNURL_DEPTH / 2).move(z=KNOB_HEIGHT))
s3d.chamfer(knob, CHAMFER_SIZE, edges="top")