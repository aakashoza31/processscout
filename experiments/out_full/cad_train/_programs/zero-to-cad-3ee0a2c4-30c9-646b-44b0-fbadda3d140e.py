import sand3d as s3d
import math

WINDOW_WIDTH = 80.0
WINDOW_HEIGHT = 60.0
WINDOW_THICKNESS = 5.0
OUTER_MARGIN_FACTOR = 0.95
INNER_MARGIN_FACTOR = 0.7
GRID_SPACING = 8.0
HOLE_DIAMETER = 2.0
CLIP_WIDTH = 6.0
CLIP_HEIGHT = 12.0
CLIP_THICKNESS = 3.0
CLIP_OFFSET = 2.0
CLIP_OVERLAP = 0.5
CHAMFER_DISTANCE = 0.5

outer_taper = math.degrees(math.atan((1 - OUTER_MARGIN_FACTOR) * WINDOW_WIDTH / (2 * WINDOW_THICKNESS)))
inner_taper = math.degrees(math.atan((1 - OUTER_MARGIN_FACTOR) * INNER_MARGIN_FACTOR * WINDOW_WIDTH / (2 * WINDOW_THICKNESS)))
frame = s3d.extrude("WindowFrame", s3d.rect(WINDOW_WIDTH, WINDOW_HEIGHT), WINDOW_THICKNESS, taper=outer_taper)
opening = s3d.extrude("Opening", s3d.rect(WINDOW_WIDTH * INNER_MARGIN_FACTOR, WINDOW_HEIGHT * INNER_MARGIN_FACTOR), WINDOW_THICKNESS, taper=inner_taper)
s3d.cut(frame, opening)
left_x = -WINDOW_WIDTH / 2 + CLIP_THICKNESS / 2 - CLIP_OVERLAP
right_x = WINDOW_WIDTH / 2 - CLIP_THICKNESS / 2 + CLIP_OVERLAP
clip_z = WINDOW_THICKNESS / 2 + CLIP_THICKNESS / 2
left_clip = s3d.box("LeftClip", CLIP_WIDTH, CLIP_HEIGHT, CLIP_THICKNESS)
right_clip = s3d.box("RightClip", CLIP_WIDTH, CLIP_HEIGHT, CLIP_THICKNESS)
s3d.chamfer(left_clip, CHAMFER_DISTANCE, angle=30)
s3d.chamfer(right_clip, CHAMFER_DISTANCE, angle=30)
s3d.at(left_clip, x=left_x, z=clip_z)
s3d.at(right_clip, x=right_x, z=clip_z)
s3d.join(frame, left_clip, right_clip)