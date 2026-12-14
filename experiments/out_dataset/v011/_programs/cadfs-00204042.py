import sand3d as s3d

WIDTH = 100.0
HEIGHT = 100.0
DEPTH = 100.0
SIDE_WALL = 25.0
OPENING_FLOOR = 50.0
HOLE_CENTER_X = WIDTH / 2.0
HOLE_CENTER_Y = 15.0
HOLE_RADIUS = 7.5
EDGE_CHAMFER = 5.0
EDGE_FILLET = 3.0
POCKET_DEPTH = 20.0
RELIEF_WIDTH = 10.0
RELIEF_HEIGHT = 10.0
RELIEF_SPACING = 10.0
RELIEF_START = 15.0
RELIEF_BOTTOM = 10.0

body = s3d.box("body", WIDTH, DEPTH, HEIGHT)
opening = s3d.at(s3d.box("upper opening", WIDTH - 2.0 * SIDE_WALL, DEPTH + 2.0 * EDGE_CHAMFER, HEIGHT - OPENING_FLOOR + EDGE_CHAMFER), z=OPENING_FLOOR)
s3d.cut(body, opening)
s3d.hole(body, 2.0 * HOLE_RADIUS, on=s3d.Frame((0, -DEPTH / 2.0 - EDGE_CHAMFER, HOLE_CENTER_Y), normal=(0, 1, 0), up=(0, 0, 1)))
front = s3d.bbox(body, "-Y").move(z=RELIEF_BOTTOM + RELIEF_HEIGHT / 2.0)
relief_frames = s3d.grid(4, 1, RELIEF_WIDTH + RELIEF_SPACING, on=front.move(x=-WIDTH / 2.0 + RELIEF_START + RELIEF_WIDTH / 2.0))
s3d.pocket(body, s3d.rect(RELIEF_WIDTH, RELIEF_HEIGHT), depth=POCKET_DEPTH, on=relief_frames)
s3d.chamfer(body, EDGE_FILLET, angle=25)