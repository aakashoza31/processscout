import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 6.0
FRAME_OUTER_RADIUS = 30.0
FRAME_INNER_RADIUS = 24.0
FRAME_HEIGHT = 8.0
FILLET_RADIUS = 1.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 4.0
CHAMFER_DISTANCE = 0.5
MOUNT_HOLE_DIAMETER = 3.0
CORNER_OFFSET = 10.0

plate = s3d.box("plate", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, BASE_LENGTH - 2 * CORNER_OFFSET, BASE_WIDTH - 2 * CORNER_OFFSET))
frame_plane = plate.face("top").turn(rz=30)
outer = s3d.extrude("outer_frame", s3d.polygon(6, FRAME_OUTER_RADIUS), FRAME_HEIGHT, on=frame_plane)
s3d.fillet(outer, FILLET_RADIUS, edges="side")
s3d.join(plate, outer)
inner = s3d.extrude("inner_recess", s3d.polygon(6, FRAME_INNER_RADIUS), FRAME_HEIGHT, on=frame_plane)
s3d.cut(plate, inner)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH + CHAMFER_DISTANCE, on=s3d.ring(6, FRAME_OUTER_RADIUS))