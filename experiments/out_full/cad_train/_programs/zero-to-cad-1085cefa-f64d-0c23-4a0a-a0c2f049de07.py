import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 6.0
FRAME_OUTER = 70.0
FRAME_INNER = 60.0
FRAME_HEIGHT = 12.0
CHAMFER_SIZE = 2.0
BOLT_HOLE_DIAMETER = 5.0
BOLT_OFFSET = FRAME_OUTER / 2 - 5.0

base = s3d.box("Part", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
frame = s3d.extrude("Frame", s3d.rect(FRAME_OUTER, FRAME_OUTER), FRAME_HEIGHT)
frame = s3d.at(frame, z=PLATE_THICKNESS)
s3d.pocket(frame, s3d.rect(FRAME_INNER, FRAME_INNER), depth=FRAME_HEIGHT)
s3d.join(base, frame)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")
s3d.hole(base, BOLT_HOLE_DIAMETER, depth=PLATE_THICKNESS + FRAME_HEIGHT + 1.0, on=s3d.grid(2, 2, 2 * BOLT_OFFSET, 2 * BOLT_OFFSET))