import sand3d as s3d
OUTER_RADIUS = 45.0
INNER_RADIUS = 30.0
CAP_HEIGHT = 20.0
LATCH_THICKNESS = 2.0
LATCH_WIDTH = 5.0
CHAMFER_SIZE = 0.7
BLIND_HOLE_DIAMETER = 10.0
BLIND_HOLE_DEPTH = 12.0
base = s3d.revolve("cap", [(INNER_RADIUS, 0), (INNER_RADIUS, CAP_HEIGHT), (OUTER_RADIUS, CAP_HEIGHT), (OUTER_RADIUS, 0)])
base = s3d.transform(base, rx=-90, z=OUTER_RADIUS)
flange = s3d.extrude("flange", s3d.circle(2 * (OUTER_RADIUS + LATCH_WIDTH)), LATCH_THICKNESS)
flange = s3d.at(flange, z=OUTER_RADIUS + CAP_HEIGHT - LATCH_THICKNESS)
base = s3d.join(base, flange)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")