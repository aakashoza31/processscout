import sand3d as s3d
import math

CLIP_TOTAL_LENGTH = 80.0
CLIP_BODY_RADIUS = 12.0
CLIP_WALL_THICKNESS = 2.0
CLIP_TIP_ANGLE = 30.0
KNURL_START_RATIO = 0.35
KNURL_END_RATIO = 0.70
KNURL_PITCH = 3.0
KNURL_DEPTH = 0.5
CHAMFER_DISTANCE = 1.0

inner_radius = CLIP_BODY_RADIUS - CLIP_WALL_THICKNESS
clip_tip_length = CLIP_BODY_RADIUS / math.tan(math.radians(CLIP_TIP_ANGLE / 2))
clip_body_length = CLIP_TOTAL_LENGTH - clip_tip_length
knurl_start = clip_body_length * KNURL_START_RATIO
knurl_end = clip_body_length * KNURL_END_RATIO
knurl_height = knurl_end - knurl_start
num_knurl = int(2 * math.pi * CLIP_BODY_RADIUS / KNURL_PITCH)

profile = s3d.poly([
    (inner_radius, 0),
    (CLIP_BODY_RADIUS, 0),
    (CLIP_BODY_RADIUS, clip_body_length),
    s3d.spline([
        (CLIP_BODY_RADIUS, clip_body_length),
        (CLIP_BODY_RADIUS, clip_body_length + clip_tip_length / 2),
        (inner_radius, CLIP_TOTAL_LENGTH),
    ]),
    (inner_radius, 0),
])
core = s3d.revolve("ClipCore", profile)
cutter = s3d.extrude("knurl cutter", s3d.polygon(6, KNURL_PITCH), knurl_height)
cutter = s3d.at(cutter, z=knurl_start)
core = s3d.cut(core, s3d.at(cutter, on=s3d.ring(num_knurl, CLIP_BODY_RADIUS - KNURL_DEPTH / 2)))