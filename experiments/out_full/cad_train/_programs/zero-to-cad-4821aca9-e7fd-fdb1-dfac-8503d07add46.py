import sand3d as s3d
import math

CLIP_THICKNESS = 5.0
OUTER_RADIUS = 30.0
INNER_RADIUS = 20.0
OPEN_GAP_WIDTH = 12.0
RELIEF_GROOVE_WIDTH = 4.0
RELIEF_GROOVE_DEPTH = 1.5
HOLE_DIAMETER = 6.0
HOLE_SPACING = 40.0

profile = s3d.poly([
    s3d.arc(center=(0.9767, 0), r=OUTER_RADIUS, start=-90, end=90),
    (-OPEN_GAP_WIDTH + 0.9767, INNER_RADIUS),
    s3d.arc(center=(-OPEN_GAP_WIDTH + 0.9767, 0), r=INNER_RADIUS, start=90, end=270),
])
clip = s3d.extrude("Clip", profile, CLIP_THICKNESS)
groove = s3d.box("relief", RELIEF_GROOVE_DEPTH * 2, RELIEF_GROOVE_WIDTH, (OUTER_RADIUS - INNER_RADIUS) * 2)
s3d.cut(clip, s3d.at(groove, x=-OPEN_GAP_WIDTH-INNER_RADIUS+RELIEF_GROOVE_DEPTH/2+0.9767, z=CLIP_THICKNESS/2))
frames = [
    s3d.Frame((math.sqrt(OUTER_RADIUS**2-(HOLE_SPACING/2)**2)-5+0.9767, -HOLE_SPACING/2, CLIP_THICKNESS/2), normal=(-math.sqrt(1-(HOLE_SPACING/(2*OUTER_RADIUS))**2), 0, HOLE_SPACING/(2*OUTER_RADIUS))),
    s3d.Frame((math.sqrt(OUTER_RADIUS**2-(HOLE_SPACING/2)**2)-5+0.9767, HOLE_SPACING/2, CLIP_THICKNESS/2), normal=(-math.sqrt(1-(HOLE_SPACING/(2*OUTER_RADIUS))**2), 0, -HOLE_SPACING/(2*OUTER_RADIUS))),
]
s3d.hole(clip, HOLE_DIAMETER, depth=CLIP_THICKNESS, on=frames)