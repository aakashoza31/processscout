import sand3d as s3d

BASE_WIDTH = 70.0
BASE_DEPTH = 40.0
BASE_HEIGHT = 4.0
BASE_CORNER_RADIUS = 2.0
CLIP_THICKNESS = 3.0
CLIP_WIDTH = 30.0
CLIP_LENGTH = 80.0
V_GROOVE_ANGLE = 60.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 18.0
CHAMFER_DISTANCE = 0.5

base = s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=BASE_CORNER_RADIUS), BASE_HEIGHT)
clip_profile = s3d.poly([
    (-CLIP_LENGTH / 2, -CLIP_WIDTH / 2),
    (-CLIP_LENGTH / 2, CLIP_WIDTH / 2),
    s3d.arc(center=(0, CLIP_WIDTH / 2), r=CLIP_THICKNESS / 2, start=180, end=360),
    (CLIP_LENGTH / 2, CLIP_WIDTH / 2),
    (CLIP_LENGTH / 2, -CLIP_WIDTH / 2),
])
clip = s3d.at(s3d.extrude("Clip", clip_profile, CLIP_THICKNESS), z=BASE_HEIGHT)
s3d.join(base, clip)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(4, 1, HOLE_SPACING).move(x=-CLIP_LENGTH / 2 + HOLE_SPACING + 3 * HOLE_SPACING / 2))