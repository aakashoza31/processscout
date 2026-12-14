import sand3d as s3d

BASE_RADIUS = 40.0
BASE_HEIGHT = 8.0
FRAME_RADIUS = 30.0
FRAME_HEIGHT = 12.0
CENTRAL_HOLE_DIAMETER = 8.0
CSK_SHAFT_DIAMETER = 4.0
CSK_ANGLE = 82.0
CSK_DEPTH = BASE_HEIGHT + FRAME_HEIGHT
COUNTERSUNK_RADIUS = 20.0
CHAMFER_SIZE = 0.5

base = s3d.cylinder("base", BASE_RADIUS * 2, BASE_HEIGHT)
frame = s3d.extrude("hex frame", s3d.polygon(6, FRAME_RADIUS / 2), FRAME_HEIGHT)
frame = s3d.at(frame, z=BASE_HEIGHT)
part = s3d.join(base, frame)
s3d.hole(part, CENTRAL_HOLE_DIAMETER)
s3d.hole(part, CSK_SHAFT_DIAMETER, on=s3d.ring(8, COUNTERSUNK_RADIUS))