import sand3d as s3d
import math

OUTER_RADIUS = 19.05
INNER_RADIUS = OUTER_RADIUS / 2
EXTRUSION_DEPTH = 25.4
CLIP_HEIGHT = 14.25
BOOLEAN_MARGIN = EXTRUSION_DEPTH / 100

CLIP_ANGLE = math.degrees(math.asin(CLIP_HEIGHT / OUTER_RADIUS))
profile = s3d.poly([
    s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=180 - CLIP_ANGLE, end=360 + CLIP_ANGLE),
])
part = s3d.extrude("Part", profile, EXTRUSION_DEPTH)
s3d.hole(part, INNER_RADIUS * 2)