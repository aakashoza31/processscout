import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 50.0
HEIGHT = 20.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 3.0
WALL_THICKNESS = 2.0
FILLET_RADIUS = 5.0
CHAMFER_DEPTH = 0.5
HOLE_DIAMETER = 5.0
HOLE_COUNT = 4
HOLE_PITCH_ANGLE = 90.0

ring = s3d.cylinder("ring", OUTER_DIAMETER, HEIGHT)
s3d.hole(ring, INNER_DIAMETER, depth=HEIGHT-RIB_HEIGHT, on=ring.face("bottom"))
s3d.hole(ring, INNER_DIAMETER+2*RIB_WIDTH, depth=RIB_HEIGHT, on=ring.face("top"))
s3d.fillet(ring, FILLET_RADIUS, edges="bottom")
s3d.chamfer(ring, CHAMFER_DEPTH, edges="top", angle=30.0)
s3d.hole(ring, HOLE_DIAMETER, depth=RIB_HEIGHT, on=s3d.ring(HOLE_COUNT, OUTER_DIAMETER/2-WALL_THICKNESS/2).move(z=HEIGHT))