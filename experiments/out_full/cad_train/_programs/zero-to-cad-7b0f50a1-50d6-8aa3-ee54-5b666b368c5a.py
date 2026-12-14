import sand3d as s3d

BASE_WIDTH = 60.0
BASE_DEPTH = 40.0
BASE_THICKNESS = 4.0
CORNER_FILLET = 5.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 20.0
SLOT_SPACING = 10.0
NUM_SLOTS = 3
MOUNT_HOLE_DIA = 5.0
COUNTERSINK_DIA = 9.0
COUNTERSINK_ANGLE = 90.0
CLIP_WALL = 2.0
CLIP_HEIGHT = 12.0
CLIP_FUNNEL_LEN = 5.0

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=CORNER_FILLET), BASE_THICKNESS)
s3d.hole(base, MOUNT_HOLE_DIA, csk=(COUNTERSINK_DIA, COUNTERSINK_ANGLE), on=s3d.grid(2, 1, BASE_WIDTH / 2))
s3d.pocket(base, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=BASE_THICKNESS, on=s3d.grid(NUM_SLOTS, 1, SLOT_SPACING))
inner_radius = CLIP_FUNNEL_LEN / 2
sweep_radius = CLIP_FUNNEL_LEN + CLIP_FUNNEL_LEN / 2
clip_y = -BASE_DEPTH / 2 + CLIP_WALL / 2
clip_profile = s3d.poly([(-sweep_radius, -sweep_radius), (-sweep_radius, -inner_radius), s3d.arc(center=(0, -inner_radius), r=inner_radius + CLIP_WALL / 2, start=180, end=0), (sweep_radius, -inner_radius), (sweep_radius, -sweep_radius), (inner_radius, -sweep_radius), (inner_radius, -inner_radius), s3d.arc(center=(0, -inner_radius), r=inner_radius - CLIP_WALL / 2, start=0, end=180), (-inner_radius, -inner_radius), (-inner_radius, -sweep_radius)])
clip = s3d.extrude("clip", clip_profile, CLIP_HEIGHT)
clip = s3d.at(clip, y=clip_y + 3.6, z=BASE_THICKNESS)
base = s3d.at(base, y=3.6)
s3d.join(base, clip)