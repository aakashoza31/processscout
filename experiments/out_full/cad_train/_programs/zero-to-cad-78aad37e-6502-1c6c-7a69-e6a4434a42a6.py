import sand3d as s3d
import math

SHEET_THICKNESS = 2.0
CLIP_LENGTH = 80.0
CLIP_HEIGHT = 30.0
LATCH_RADIUS = 15.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
FILLET_RADIUS = 3.0

arc_radius = math.sqrt((LATCH_RADIUS / 2) ** 2 + (LATCH_RADIUS / 2) ** 2)
profile = s3d.poly([
    (0, FILLET_RADIUS),
    s3d.arc(center=(FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=180, end=90),
    (CLIP_LENGTH - LATCH_RADIUS, 0),
    s3d.arc(center=(CLIP_LENGTH - LATCH_RADIUS / 2, LATCH_RADIUS / 2), r=arc_radius, start=225, end=45),
    (CLIP_LENGTH, CLIP_HEIGHT),
    (0, CLIP_HEIGHT),
])
clip = s3d.extrude("clip", profile, SHEET_THICKNESS)
s3d.hole(clip, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING).move(x=CLIP_LENGTH / 2, y=CLIP_HEIGHT / 2))
s3d.transform(clip, x=-CLIP_LENGTH / 2, y=-CLIP_HEIGHT / 2)