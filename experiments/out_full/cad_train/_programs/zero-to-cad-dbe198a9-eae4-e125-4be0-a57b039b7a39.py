import sand3d as s3d

WIDTH = 90.0
DEPTH = 70.0
THICKNESS = 5.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 1.5
HOLE_DIAMETER = 4.0
BLIND_DEPTH = 3.0
EDGE_CHAMFER = 0.5
HOLE_MARGIN = 8.0

panel = s3d.box("Panel", WIDTH, DEPTH, THICKNESS)
s3d.chamfer(panel, EDGE_CHAMFER, edges="side", angle=30)
s3d.pocket(panel, s3d.rect(WIDTH, DEPTH), depth=GROOVE_DEPTH, on=panel.face("top"))
s3d.hole(panel, HOLE_DIAMETER, depth=BLIND_DEPTH, on=[(-WIDTH / 2 + HOLE_MARGIN, -DEPTH / 2 + HOLE_MARGIN), (WIDTH / 2 - HOLE_MARGIN, -DEPTH / 2 + HOLE_MARGIN), (-WIDTH / 2 + HOLE_MARGIN, DEPTH / 2 - HOLE_MARGIN), (WIDTH / 2 - HOLE_MARGIN, DEPTH / 2 - HOLE_MARGIN)])