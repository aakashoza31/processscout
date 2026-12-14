import sand3d as s3d

RIGHT_X = 26.28
LEFT_X = -18.81
TOP_Z = 21.48
BOTTOM_Z = -21.58
EXTRUSION_OFFSET = 25.4
EXTRUSION_DEPTH = 26.99
HOLE_RADIUS = 10.52
CHAMFER_WIDTH = 2.54

WIDTH = RIGHT_X - LEFT_X
HEIGHT = TOP_Z - BOTTOM_Z
BODY_CENTER_X = (RIGHT_X + LEFT_X) / 2
HOLE_X = -BODY_CENTER_X
HOLE_Z = -HEIGHT / 2 - BOTTOM_Z
body = s3d.extrude("parametric_body", s3d.rect(WIDTH, HEIGHT), EXTRUSION_DEPTH)
body = s3d.hole(body, 2 * HOLE_RADIUS, on=(HOLE_X, HOLE_Z))
body = s3d.chamfer(body, CHAMFER_WIDTH / 5, edges="top bottom")
body = s3d.at(body, rx=90, y=EXTRUSION_DEPTH / 2, z=HEIGHT / 2)