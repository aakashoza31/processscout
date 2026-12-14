import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_RADIUS = 10.0
BASE_THICKNESS = 5.0
FRAME_OUTER_RADIUS = 38.0
FRAME_INNER_RADIUS = 34.0
FRAME_HEIGHT = 6.0
CENTRAL_HOLE_DIAMETER = 10.0
HOLE_DIAMETER = 3.0
HOLE_CIRCLE_RADIUS = 22.0
NINE_HOLE_COUNT = 9
CHAMFER_DISTANCE = 0.5
FILLET_DISTANCE = 0.2

base = s3d.extrude("base", s3d.circle(OUTER_RADIUS * 2), BASE_THICKNESS)
s3d.hole(base, INNER_RADIUS * 2)
frame_plane = s3d.Frame((0, 0, BASE_THICKNESS)).turn(rz=90)
frame = s3d.extrude("frame", s3d.polygon(5, FRAME_OUTER_RADIUS), FRAME_HEIGHT, on=frame_plane)
frame_inner = s3d.extrude("frame inner", s3d.polygon(5, FRAME_INNER_RADIUS), FRAME_HEIGHT, on=frame_plane)
s3d.cut(frame, frame_inner)
s3d.join(base, frame)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(NINE_HOLE_COUNT, HOLE_CIRCLE_RADIUS))