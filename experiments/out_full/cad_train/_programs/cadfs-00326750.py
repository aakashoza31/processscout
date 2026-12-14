import sand3d as s3d

LENGTH = 40
HEIGHT = 18
SHOULDER_X = 8
SHOULDER_Y = 4
UPPER_SHOULDER_Y = HEIGHT - SHOULDER_Y
UPPER_SHOULDER_X = LENGTH - SHOULDER_X
DEPTH = 20
CHAMFER_WIDTH = 3
POCKET_RADIUS = 6
POCKET_DEPTH = 10
POCKET_FILLET = 0.5

body = s3d.extrude("Body", s3d.poly([
    (SHOULDER_X - LENGTH / 2, -HEIGHT / 2),
    (UPPER_SHOULDER_X - LENGTH / 2, -HEIGHT / 2),
    (LENGTH / 2, SHOULDER_Y - HEIGHT / 2),
    (LENGTH / 2, UPPER_SHOULDER_Y - HEIGHT / 2),
    (UPPER_SHOULDER_X - LENGTH / 2, HEIGHT / 2),
    (SHOULDER_X - LENGTH / 2, HEIGHT / 2),
    (-LENGTH / 2, UPPER_SHOULDER_Y - HEIGHT / 2),
    (-LENGTH / 2, SHOULDER_Y - HEIGHT / 2),
]), DEPTH)
s3d.chamfer(body, CHAMFER_WIDTH, edges="top bottom")
s3d.hole(body, POCKET_RADIUS * 2, on=s3d.Frame((0, -HEIGHT / 2, DEPTH / 2), normal=(0, -1, 0)), depth=POCKET_DEPTH)
s3d.fillet(body, POCKET_FILLET, edges="hole.rim")