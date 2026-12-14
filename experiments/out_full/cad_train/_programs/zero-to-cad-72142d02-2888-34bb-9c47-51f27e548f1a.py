import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 50.0
BASE_THICKNESS = 5.0
CLIP_ARM_LENGTH = 30.0
CLIP_ARM_WIDTH = 12.0
CLIP_WALL_THICKNESS = 2.0
INTERPENETRATION = 0.3
RIM_FILLET_RADIUS = 2.5
LATTICE_HOLE_DIAMETER = 1.6
LATTICE_ROWS = 4
LATTICE_COLS = 5

base = s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=RIM_FILLET_RADIUS), BASE_THICKNESS)
clip_start_y = BASE_DEPTH / 2 - CLIP_WALL_THICKNESS / 2
clip_bottom = BASE_THICKNESS - INTERPENETRATION
straight_length = CLIP_ARM_LENGTH * 0.6
clip_profile = s3d.poly([
    (-CLIP_ARM_WIDTH / 2, clip_start_y),
    (-CLIP_ARM_WIDTH / 2, clip_start_y + straight_length),
    s3d.arc(center=(0, clip_start_y + straight_length + CLIP_ARM_WIDTH / 2), r=CLIP_ARM_WIDTH / 2, start=180, end=0),
    (CLIP_ARM_WIDTH / 2, clip_start_y),
])
clip = s3d.at(s3d.extrude("Clip", clip_profile, CLIP_WALL_THICKNESS), z=clip_bottom)
s3d.join(base, clip)
s3d.hole(base, LATTICE_HOLE_DIAMETER, on=s3d.grid(LATTICE_COLS, LATTICE_ROWS, CLIP_ARM_WIDTH / (LATTICE_COLS + 1), CLIP_ARM_LENGTH * 0.6 / (LATTICE_ROWS + 1)).move(y=clip_start_y))