import sand3d as s3d

HALF_WIDTH = 45.0
HALF_HEIGHT = 29.0
CORNER_RADIUS = 6.35
BASE_THICKNESS = 1.5
RAISED_THICKNESS = 1.5
STEP_Y = 12.13

base = s3d.extrude("Plate_base", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT, r=CORNER_RADIUS), BASE_THICKNESS)
raised_profile = s3d.poly([
    (HALF_WIDTH, STEP_Y),
    (HALF_WIDTH, HALF_HEIGHT - CORNER_RADIUS),
    s3d.arc(center=(HALF_WIDTH - CORNER_RADIUS, HALF_HEIGHT - CORNER_RADIUS), r=CORNER_RADIUS, start=0, end=90),
    (-HALF_WIDTH + CORNER_RADIUS, HALF_HEIGHT),
    s3d.arc(center=(-HALF_WIDTH + CORNER_RADIUS, HALF_HEIGHT - CORNER_RADIUS), r=CORNER_RADIUS, start=90, end=180),
    (-HALF_WIDTH, STEP_Y),
])
raised = s3d.at(s3d.extrude("Raised_panel", raised_profile, RAISED_THICKNESS), z=BASE_THICKNESS)
s3d.join(base, raised)