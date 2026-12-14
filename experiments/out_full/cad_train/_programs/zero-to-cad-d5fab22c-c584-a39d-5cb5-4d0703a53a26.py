import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 30.0
BASE_THICKNESS = 5.0
CLIP_LEAF_THICKNESS = 4.0
CLIP_LEAF_HEIGHT = 25.0
CLIP_LEAF_WIDTH = 12.0
CLIP_TIP_RADIUS = 6.0
TAB_HEIGHT = 8.0
TAB_WIDTH = 14.0
CHAMFER_SIZE = 0.8
RIVET_HOLE_DIAMETER = 4.0
FUSION_OVERLAP = BASE_THICKNESS / 1000

base = s3d.box("mesh", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
profile = s3d.poly([
    (0, 0),
    (CLIP_LEAF_WIDTH, 0),
    (CLIP_LEAF_WIDTH, CLIP_LEAF_HEIGHT - CLIP_TIP_RADIUS),
    s3d.arc(center=(3.6, 17.2), r=8.59, start=math.degrees(math.atan2(1.8, 8.4)), end=math.degrees(math.atan2(7.8, -3.6))),
    (0, TAB_HEIGHT),
    (-TAB_WIDTH, TAB_HEIGHT),
    (-TAB_WIDTH, 0),
])
clip = s3d.extrude("clip", profile, CLIP_LEAF_THICKNESS, on=s3d.Frame((0, -BASE_WIDTH / 2, BASE_THICKNESS - FUSION_OVERLAP)))
s3d.join(base, clip)
s3d.chamfer(base, CHAMFER_SIZE)
s3d.hole(base, RIVET_HOLE_DIAMETER, on=s3d.Frame((-TAB_WIDTH / 2, -BASE_WIDTH / 2 + TAB_HEIGHT / 2, BASE_THICKNESS + CLIP_LEAF_THICKNESS)), depth=CLIP_LEAF_THICKNESS)