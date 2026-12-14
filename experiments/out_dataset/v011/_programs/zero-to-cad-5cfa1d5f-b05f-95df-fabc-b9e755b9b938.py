import sand3d as s3d
import math

SOCKET_WIDTH = 60.0
SOCKET_DEPTH = 60.0
SOCKET_HEIGHT = 30.0
POCKET_WIDTH = 40.0
POCKET_DEPTH = 40.0
POCKET_HEIGHT = 10.0
FILLET_RADIUS = 2.0
PLATE_THICKNESS = 5.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 20.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 12.0
CHAMFER_SIZE = 2.0

plate = s3d.extrude("base_plate", s3d.rect(SOCKET_WIDTH, SOCKET_DEPTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
body = s3d.at(s3d.box("socket_body", SOCKET_WIDTH - 10, SOCKET_DEPTH - 10, SOCKET_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, body)
rib_x = SOCKET_WIDTH / 2 - RIB_WIDTH / 2
rib_depth = SOCKET_DEPTH - 10
ribs = s3d.at(s3d.box("side_rib", RIB_WIDTH, rib_depth, RIB_HEIGHT), x=-rib_x, z=PLATE_THICKNESS)
rib_other = s3d.transform(s3d.copy(ribs), mirror="x")
s3d.join(plate, ribs, rib_other)
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=POCKET_HEIGHT, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_OFFSET * 2, HOLE_OFFSET * 2))
s3d.fillet(plate, FILLET_RADIUS, edges="bottom")