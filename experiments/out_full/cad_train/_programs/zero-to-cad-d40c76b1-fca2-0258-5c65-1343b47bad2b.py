import sand3d as s3d
import math

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_THICKNESS = 5.0
FRAME_HEIGHT = 8.0
TRIANGLE_SIDE = 50.0
SNAP_THICKNESS = 2.0
SNAP_WIDTH = 6.0
SNAP_HEIGHT = 5.0
HOLE_DIAMETER = 3.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0
CHAMFER_SIZE = 0.5
FILLET_SIZE = 0.8
OVERLAP = 1.0

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_DEPTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
triangle = s3d.polygon(3, 2 * TRIANGLE_SIDE / math.sqrt(3.0))
frame = s3d.extrude("triangular frame", triangle, FRAME_HEIGHT + OVERLAP)
frame = s3d.at(frame, z=BASE_THICKNESS - OVERLAP)
rib = s3d.extrude("snap rib", s3d.rect(TRIANGLE_SIDE, SNAP_THICKNESS), SNAP_HEIGHT + OVERLAP)
rib = s3d.at(rib, z=BASE_THICKNESS + FRAME_HEIGHT - OVERLAP)
s3d.join(base, frame, rib)
s3d.hole(base, HOLE_DIAMETER, on=[(-HOLE_SPACING_X / 2, -HOLE_SPACING_Y / 2), (-HOLE_SPACING_X / 2, HOLE_SPACING_Y / 2), (HOLE_SPACING_X / 2, -HOLE_SPACING_Y / 2), (HOLE_SPACING_X / 2, HOLE_SPACING_Y / 2), (0, -HOLE_SPACING_Y), (0, HOLE_SPACING_Y)])
s3d.fillet(base, FILLET_SIZE, edges="bottom")