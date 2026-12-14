import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_OFFSET = 5.0
FRAME_THICKNESS = 4.0
FRAME_HEIGHT = 8.0
BOTTOM_CHAMFER = 0.5
HOLE_CLEARANCE = 6.5
HOLE_PATTERN_RADIUS = 25.0

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS)
s3d.chamfer(base, BOTTOM_CHAMFER, edges="bottom")
outer_length = BASE_LENGTH - 2 * FRAME_OFFSET
outer_width = BASE_WIDTH - 2 * FRAME_OFFSET
inner_length = outer_length - 2 * FRAME_THICKNESS
inner_width = outer_width - 2 * FRAME_THICKNESS
frame = s3d.extrude("Frame", s3d.rect(outer_length, outer_width), FRAME_HEIGHT)
frame = s3d.cut(frame, s3d.extrude("FrameOpening", s3d.rect(inner_length, inner_width), FRAME_HEIGHT))
frame = s3d.at(frame, z=BASE_THICKNESS)
s3d.join(base, frame)
s3d.hole(base, HOLE_CLEARANCE, on=s3d.ring(8, HOLE_PATTERN_RADIUS))