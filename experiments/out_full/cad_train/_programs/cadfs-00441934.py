import sand3d as s3d

WIDTH = 200.0
HEIGHT = 400.0
DEPTH = 200.0
CHAMFER = 50.0
BOTTOM_FILLET_RADIUS = 25.0
HOLE_RADIUS = 25.0
HOLE_DEPTH = 25.0

profile = s3d.poly([
    (-WIDTH / 2 + CHAMFER, HEIGHT / 2),
    (WIDTH / 2 - CHAMFER, HEIGHT / 2),
    (WIDTH / 2, HEIGHT / 2 - CHAMFER),
    (WIDTH / 2, -HEIGHT / 2 + BOTTOM_FILLET_RADIUS),
    s3d.arc(center=(WIDTH / 2 - BOTTOM_FILLET_RADIUS, -HEIGHT / 2 + BOTTOM_FILLET_RADIUS), r=BOTTOM_FILLET_RADIUS, start=0, end=-90),
    (-WIDTH / 2 + BOTTOM_FILLET_RADIUS, -HEIGHT / 2),
    s3d.arc(center=(-WIDTH / 2 + BOTTOM_FILLET_RADIUS, -HEIGHT / 2 + BOTTOM_FILLET_RADIUS), r=BOTTOM_FILLET_RADIUS, start=-90, end=-180),
    (-WIDTH / 2, HEIGHT / 2 - CHAMFER),
])
body = s3d.extrude("ParametricBlock", profile, DEPTH)
s3d.hole(body, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=body.face("top"))