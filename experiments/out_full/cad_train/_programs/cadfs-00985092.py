import sand3d as s3d

WIDTH = 50.0
HEIGHT = 60.0
DEPTH = 60.0
CHAMFER_WIDTH = 10.0
HOLE_RADIUS = 8.0

body = s3d.extrude("ChamferedBlock", s3d.poly([(0, 0), (WIDTH, 0), (WIDTH, HEIGHT - CHAMFER_WIDTH), (WIDTH - CHAMFER_WIDTH, HEIGHT), (CHAMFER_WIDTH, HEIGHT), (0, HEIGHT - CHAMFER_WIDTH)]), DEPTH)
s3d.at(body, x=-WIDTH / 2, y=-HEIGHT / 2)
s3d.hole(body, 2 * HOLE_RADIUS, on=(0, 0))