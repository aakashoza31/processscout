import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
FRAME_HEIGHT = 8.0
FRAME_PROFILE_THICKNESS = 4.0
FRAME_MARGIN = 6.0
SCREW_DIAMETER = 4.0
COUNTERSINK_DIAMETER = 7.0
COUNTERSINK_ANGLE = 90.0
HOLE_SPACING_Y = 20.0

inner_length = PLATE_LENGTH - 2 * FRAME_MARGIN
inner_width = PLATE_WIDTH - 2 * FRAME_MARGIN
outer_frame_length = inner_length + 2 * FRAME_PROFILE_THICKNESS
outer_frame_width = inner_width + 2 * FRAME_PROFILE_THICKNESS
x_offset = inner_length / 2 - FRAME_PROFILE_THICKNESS - 2.0
top_z = PLATE_THICKNESS + FRAME_HEIGHT
plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
frame = s3d.extrude("frame", s3d.rect(outer_frame_length, outer_frame_width), FRAME_HEIGHT, on=s3d.Frame((0, 0, PLATE_THICKNESS)))
s3d.cut(frame, s3d.at(s3d.box("frame opening tool", inner_length, inner_width, FRAME_HEIGHT + top_z), z=PLATE_THICKNESS))
s3d.join(plate, frame)
s3d.hole(plate, SCREW_DIAMETER, depth=PLATE_THICKNESS + FRAME_HEIGHT, cbore=None, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE), on=s3d.grid(3, 2, 0, HOLE_SPACING_Y).move(x=-x_offset))
s3d.hole(plate, SCREW_DIAMETER, depth=PLATE_THICKNESS + FRAME_HEIGHT, cbore=None, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE), on=s3d.grid(3, 2, 0, HOLE_SPACING_Y).move(x=x_offset))