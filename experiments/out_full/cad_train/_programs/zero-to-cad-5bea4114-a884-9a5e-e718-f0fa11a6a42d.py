import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
BASE_CORNER_RADIUS = 4.0
BASE_BOTTOM_FILLET = 2.0
FRAME_OUTER_RADIUS = 30.0
FRAME_INNER_RADIUS = 22.0
FRAME_HEIGHT = 8.0
CHAMFER_SIZE = 0.5
HEX_SOCKET_FLAT = 6.0
HEX_SOCKET_DEPTH = 4.0
HEX_SOCKET_RADIUS = HEX_SOCKET_FLAT / math.sqrt(3)
HOLE_OFFSET_X = BASE_LENGTH / 2 - 12.0
HOLE_OFFSET_Y = BASE_WIDTH / 2 - 12.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=BASE_CORNER_RADIUS), BASE_THICKNESS)
base = s3d.fillet(base, BASE_BOTTOM_FILLET, edges="bottom")
frame = s3d.at(s3d.extrude("frame", s3d.circle(FRAME_OUTER_RADIUS * 2), FRAME_HEIGHT), z=BASE_THICKNESS)
base = s3d.join(base, frame)
s3d.pocket(base, s3d.circle(FRAME_INNER_RADIUS * 2), depth=FRAME_HEIGHT, on=base.face("top"))
s3d.pocket(base, s3d.polygon(6, HEX_SOCKET_RADIUS * 2), depth=HEX_SOCKET_DEPTH, on=s3d.grid(2, 2, HOLE_OFFSET_X * 2, HOLE_OFFSET_Y * 2, on=s3d.Frame((0, 0, BASE_THICKNESS))))