import sand3d as s3d
import math

BASE_WIDTH = 60.0
BASE_DEPTH = 60.0
BASE_HEIGHT = 80.0
BASE_EDGE_FILLET = 3.0
CENTRAL_POST_WIDTH = 30.0
CENTRAL_POST_HEIGHT = 20.0
DOWEL_DIAMETER = 12.0
MOUNT_HOLE_DIAMETER = 8.0
MOUNT_HOLE_OFFSET = 10.0
CHAMFER_DISTANCE = 2.0
RIB_THICKNESS = 5.0

bottom_chamfer = CHAMFER_DISTANCE / 2
base = s3d.extrude("base", s3d.rect(BASE_WIDTH - 2 * bottom_chamfer, BASE_DEPTH - 2 * bottom_chamfer, r=BASE_EDGE_FILLET - bottom_chamfer), BASE_HEIGHT - bottom_chamfer, taper=-math.degrees(math.atan(bottom_chamfer / (BASE_HEIGHT - bottom_chamfer))), on=s3d.Frame((0, 0, bottom_chamfer)))
post = s3d.extrude("post", s3d.rect(CENTRAL_POST_WIDTH, CENTRAL_POST_WIDTH), CENTRAL_POST_HEIGHT - CHAMFER_DISTANCE, on=s3d.Frame((0, 0, BASE_HEIGHT)))
post_cap = s3d.extrude("post_cap", s3d.rect(CENTRAL_POST_WIDTH, CENTRAL_POST_WIDTH), CHAMFER_DISTANCE, taper=45, on=s3d.Frame((0, 0, BASE_HEIGHT + CENTRAL_POST_HEIGHT - CHAMFER_DISTANCE)))
s3d.join(base, post, post_cap)
s3d.hole(base, DOWEL_DIAMETER, csk=(DOWEL_DIAMETER + 2 * CHAMFER_DISTANCE, 90))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, BASE_WIDTH - 2 * MOUNT_HOLE_OFFSET, BASE_DEPTH - 2 * MOUNT_HOLE_OFFSET))