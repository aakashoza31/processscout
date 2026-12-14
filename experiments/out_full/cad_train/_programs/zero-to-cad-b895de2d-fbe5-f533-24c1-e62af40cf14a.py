import sand3d as s3d
BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 5.0
FRAME_OUTER_WIDTH = 60.0
FRAME_OUTER_HEIGHT = 40.0
FRAME_THICKNESS = 4.0
FRAME_HEIGHT = 8.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 4.0
HOLE_PATTERN_RADIUS = 30.0
base = s3d.extrude("base", s3d.rect(BASE_LENGTH + 2 * CHAMFER_SIZE, BASE_WIDTH + 2 * CHAMFER_SIZE, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
frame_outer = s3d.extrude("frame_outer", s3d.ellipse(FRAME_OUTER_WIDTH, FRAME_OUTER_HEIGHT), FRAME_HEIGHT)
frame_inner = s3d.extrude("frame_inner", s3d.ellipse(FRAME_OUTER_WIDTH - 2 * FRAME_THICKNESS, FRAME_OUTER_HEIGHT - 2 * FRAME_THICKNESS), FRAME_HEIGHT)
frame = s3d.at(s3d.cut(frame_outer, frame_inner), z=BASE_THICKNESS)
s3d.join(base, frame)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(8, HOLE_PATTERN_RADIUS, start=0, angle=360))