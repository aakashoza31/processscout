import sand3d as s3d
import math

OUTER_WIDTH = 180.0
OUTER_HEIGHT = 120.0
FRAME_WIDTH = 15.0
EXTRUSION_DEPTH = 25.0
EXTRUSION_OFFSET = 25.0
BAR_WIDTH = 12.0

half_width = OUTER_WIDTH / 2
half_height = OUTER_HEIGHT / 2
inner_height = OUTER_HEIGHT - 2 * FRAME_WIDTH

bottom = s3d.at(s3d.box("bottom_frame", OUTER_WIDTH, FRAME_WIDTH, EXTRUSION_DEPTH), y=-half_height + FRAME_WIDTH / 2)
top = s3d.at(s3d.box("top_frame", OUTER_WIDTH, FRAME_WIDTH, EXTRUSION_DEPTH), y=half_height - FRAME_WIDTH / 2)
left = s3d.at(s3d.box("left_frame", FRAME_WIDTH, inner_height, EXTRUSION_DEPTH), x=-half_width + FRAME_WIDTH / 2)
right = s3d.at(s3d.box("right_frame", FRAME_WIDTH, inner_height, EXTRUSION_DEPTH), x=half_width - FRAME_WIDTH / 2)

# Sketch-defined endpoints of the straight internal members, in millimetres.
bar_segments = [
    ((-62.09, 45.0), (-48.63, -21.89)),
    ((-48.37, 45.0), (-36.68, -16.87)),
    ((-2.84, -45.0), (-0.16, -12.45)),
    ((16.92, 45.0), (12.79, 3.94)),
    ((-75.0, -32.98), (-48.63, -21.89)),
    ((-75.0, -45.0), (-46.48, -32.60)),
    ((11.65, -7.32), (7.86, -45.0)),
    ((12.79, 3.94), (75.0, 30.11)),
    ((0.78, -1.11), (4.57, 45.0)),
    ((-34.68, -27.46), (-31.36, -45.0)),
    ((-36.68, -16.87), (0.78, -1.11)),
    ((-46.48, -32.60), (-43.98, -45.0)),
    ((-34.68, -27.46), (-0.16, -12.45)),
]

def member(start, end):
    dx = end[0] - start[0]
    dy = end[1] - start[1]
    length = math.sqrt(dx * dx + dy * dy)
    angle = math.degrees(math.atan2(dy, dx))
    return s3d.at(s3d.extrude("internal_member", s3d.rect(length, BAR_WIDTH), EXTRUSION_DEPTH), x=(start[0] + end[0]) / 2, y=(start[1] + end[1]) / 2, rz=angle)

members = [member(start, end) for start, end in bar_segments]
frame = s3d.join(bottom, top, left, right, members)