import sand3d as s3d
OUTER_WIDTH = 70.0
OUTER_DEPTH = 50.0
HEIGHT = 20.0
WALL_THICKNESS = 2.0
KEYWAY_WIDTH = 5.0
KEYWAY_OFFSET = 10.0
CLEARANCE_HOLE_DIA = 3.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
HOLE_MARGIN_X = 10.0
HOLE_MARGIN_Y = 8.0
CHAMFER = 0.8
socket = s3d.box("socket", OUTER_WIDTH, OUTER_DEPTH, HEIGHT)
s3d.pocket(socket, s3d.rect(OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_DEPTH - 2 * WALL_THICKNESS), depth=HEIGHT - WALL_THICKNESS, on=socket.face("bottom"))
keyway = s3d.at(s3d.extrude("keyway tool", s3d.rect(OUTER_WIDTH, KEYWAY_WIDTH), WALL_THICKNESS + 0.5), y=-0.5 * OUTER_DEPTH + KEYWAY_OFFSET)
s3d.cut(socket, keyway)
front = s3d.Frame((0, -OUTER_DEPTH / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
hole_frames = s3d.grid(3, 2, HOLE_SPACING_X, HOLE_SPACING_Y, on=front).move(x=-5, z=HOLE_MARGIN_Y)
s3d.hole(socket, CLEARANCE_HOLE_DIA, depth=WALL_THICKNESS + 2 * CHAMFER, on=hole_frames)
s3d.chamfer(socket, CHAMFER, angle=30)