import sand3d as s3d
import math

CLIP_LENGTH = 80.0
CLIP_WIDTH = 10.0
BASE_HEIGHT = 20.0
HOOK_RADIUS = 6.0
HOLE_POSITION = 30.0
HOLE_DIAMETER = 4.0
HOLE_CSK_DIAMETER = 7.0
HOLE_CSK_ANGLE = 82.0
CHAMFER = 0.8

clip = s3d.extrude("Clip", s3d.poly([(0, 0), (CLIP_LENGTH - HOOK_RADIUS, 0), s3d.arc(center=(CLIP_LENGTH - HOOK_RADIUS / 2, HOOK_RADIUS / 2), r=HOOK_RADIUS / math.sqrt(2), start=-135, end=-45), (CLIP_LENGTH, BASE_HEIGHT), (0, BASE_HEIGHT)]), CLIP_WIDTH)
s3d.hole(clip, HOLE_DIAMETER, csk=(HOLE_CSK_DIAMETER, HOLE_CSK_ANGLE), on=s3d.Frame((HOLE_POSITION, BASE_HEIGHT / 2, CLIP_WIDTH), normal=(0, 0, -1)))
s3d.chamfer(clip, CHAMFER, angle=28.65)