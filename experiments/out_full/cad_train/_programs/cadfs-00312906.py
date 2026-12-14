import sand3d as s3d

SIDE = 50.0
HEIGHT = 90.0
CHAMFER = 5.0
HOLE_RADIUS = 7.5
HOLE_DEPTH = 20.0

body = s3d.box("Block", SIDE, SIDE, HEIGHT - CHAMFER)
top = s3d.extrude("Top chamfer", s3d.rect(SIDE, SIDE), CHAMFER, taper=45)
top = s3d.at(top, z=HEIGHT - CHAMFER)
s3d.join(body, top)
s3d.hole(body, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=body.face("top"))