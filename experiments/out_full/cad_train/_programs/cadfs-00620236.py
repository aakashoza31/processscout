import sand3d as s3d

WIDTH = 100.0
HEIGHT = 100.0
CORNER_RADIUS = 25.0
EXTRUSION_DEPTH = 60.0
EXTRUSION_OFFSET = 25.0
EDGE_FILLET_RADIUS = 5.0
POCKET_RADIUS = 25.0
POCKET_DEPTH = 25.0

body = s3d.extrude("RoundedBlock", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), EXTRUSION_DEPTH)
body = s3d.at(body, z=EXTRUSION_OFFSET)
s3d.fillet(body, EDGE_FILLET_RADIUS, edges="top bottom")
s3d.hole(body, 2 * POCKET_RADIUS, depth=POCKET_DEPTH, on=body.face("top").move(x=-3.27, y=0.685))