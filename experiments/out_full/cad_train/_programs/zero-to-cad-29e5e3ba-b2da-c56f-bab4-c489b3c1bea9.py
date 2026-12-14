import sand3d as s3d

WIDTH = 60.0
DEPTH = 25.0
HEIGHT = 30.0
ARC_RADIUS = 12.0
VERTICAL_FILLET = 2.0
TOP_FILLET = 1.5
CHAMFER_DIST = 0.8
CLEARANCE_HOLE_DIA = 6.0
HOLE_OFFSET_X = 0.0
HOLE_OFFSET_Y = 15.0

body = s3d.extrude("ParametricBody", s3d.poly([(-WIDTH / 2, 0), (WIDTH / 2, 0), (WIDTH / 2, HEIGHT - ARC_RADIUS), s3d.arc(center=(WIDTH / 2 - ARC_RADIUS, HEIGHT - ARC_RADIUS), r=ARC_RADIUS, start=0, end=90), (-WIDTH / 2, HEIGHT)]), DEPTH)
s3d.fillet(body, VERTICAL_FILLET, edges="side")
s3d.fillet(body, TOP_FILLET, edges="top")
s3d.chamfer(body, CHAMFER_DIST, edges="bottom")
s3d.hole(body, CLEARANCE_HOLE_DIA, on=(HOLE_OFFSET_X, HOLE_OFFSET_Y))