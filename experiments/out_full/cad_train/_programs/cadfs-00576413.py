import sand3d as s3d

WIDTH = 50.0
LENGTH = 100.0
THICKNESS = 25.4
OUTER_CHAMFER = 5.08
HOLE_RADIUS = 10.0
HOLE_DEPTH = 12.7
HOLE_FILLET = 2.54

body = s3d.extrude("chamfered_block", s3d.rect(WIDTH, LENGTH), THICKNESS, taper=0)
s3d.chamfer(body, OUTER_CHAMFER, edges="top", angle=45)
s3d.hole(body, HOLE_RADIUS * 2, depth=THICKNESS - HOLE_DEPTH)
s3d.fillet(body, HOLE_FILLET, edges="hole")