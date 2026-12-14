import sand3d as s3d

BASE_HEIGHT = 20.0
RECESS_DEPTH = 11.0
RECESS_RADIUS = 16.0
BASE_HOLE_RADIUS = 10.0
TUBE_OUTER_RADIUS = 11.95
TUBE_INNER_RADIUS = 10.0
TUBE_HEIGHT = 30.0
CORNER_CHAMFER = 2.0
EDGE_FILLET = 1.0

# The source sketch defines the six flange corners in this XY outline.
FLANGE_OUTLINE = [(8.51, -24.55), (-17.01, -19.64), (-25.51, 4.91), (-8.51, 24.55), (17.01, 19.64), (25.51, -4.91)]
body = s3d.extrude("Flange", s3d.poly(FLANGE_OUTLINE), BASE_HEIGHT)
s3d.hole(body, BASE_HOLE_RADIUS * 2, depth=BASE_HEIGHT)
s3d.pocket(body, s3d.circle(RECESS_RADIUS * 2), depth=RECESS_DEPTH, on=body.face("top"))
tube_bottom = BASE_HEIGHT - RECESS_DEPTH
tube = s3d.at(s3d.tube("Tube", TUBE_OUTER_RADIUS * 2, TUBE_INNER_RADIUS * 2, TUBE_HEIGHT), z=tube_bottom)
s3d.join(body, tube)
s3d.chamfer(body, EDGE_FILLET, angle=20)