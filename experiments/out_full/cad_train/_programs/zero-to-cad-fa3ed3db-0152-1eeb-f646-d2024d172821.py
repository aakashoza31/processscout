import sand3d as s3d

BODY_RADIUS = 20.0
BODY_HEIGHT = 40.0
WALL_THICKNESS = 2.0
CENTRAL_HOLE_DIA = 6.0
FILLET_RADIUS = 2.0

body = s3d.cylinder("Body", BODY_RADIUS * 2, BODY_HEIGHT)
s3d.hole(body, CENTRAL_HOLE_DIA)
s3d.fillet(body, FILLET_RADIUS, edges="top bottom")