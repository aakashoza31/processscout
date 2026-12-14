import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_OUTER_MAJOR = 70.0
FRAME_OUTER_MINOR = 50.0
FRAME_THICKNESS = 3.0
FRAME_HEIGHT = 8.0
HOLE_DIAMETER = 3.0
HOLE_COUNT = 8
HOLE_PATTERN_RADIUS = 20.0
CHAMFER_DISTANCE = 0.5

base = s3d.extrude("Part", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_DISTANCE), BASE_THICKNESS)
outer_frame = s3d.at(s3d.extrude("frame outer", s3d.ellipse(FRAME_OUTER_MAJOR, FRAME_OUTER_MINOR), FRAME_HEIGHT), z=BASE_THICKNESS)
inner_frame = s3d.at(s3d.extrude("frame opening", s3d.ellipse(FRAME_OUTER_MAJOR - 2 * FRAME_THICKNESS, FRAME_OUTER_MINOR - 2 * FRAME_THICKNESS), FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.cut(outer_frame, inner_frame)
s3d.join(base, outer_frame)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_PATTERN_RADIUS))