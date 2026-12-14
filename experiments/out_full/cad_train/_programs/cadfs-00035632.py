import sand3d as s3d

BASE_RADIUS = 12.5
BASE_HEIGHT = 1.5
LOWER_STEP_RADIUS = 7.5
LOWER_STEP_HEIGHT = 1.0
MIDDLE_RADIUS = 7.75
MIDDLE_HEIGHT = 1.0
UPPER_STEP_RADIUS = 7.5
UPPER_STEP_HEIGHT = 2.0
HOLE_RADIUS = 1.75
FILLET_RADIUS = 0.25

z_base_top = BASE_HEIGHT
z_middle_bottom = z_base_top + LOWER_STEP_HEIGHT
z_middle_top = z_middle_bottom + MIDDLE_HEIGHT
z_top = z_middle_top + UPPER_STEP_HEIGHT

profile = [
    (0, 0),
    (BASE_RADIUS, 0),
    (BASE_RADIUS, z_base_top),
    (LOWER_STEP_RADIUS, z_base_top),
    (LOWER_STEP_RADIUS, z_middle_bottom),
    s3d.arc(center=(LOWER_STEP_RADIUS, z_middle_bottom + FILLET_RADIUS), r=FILLET_RADIUS, start=-90, end=0),
    (MIDDLE_RADIUS, z_middle_top - FILLET_RADIUS),
    s3d.arc(center=(UPPER_STEP_RADIUS, z_middle_top - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90),
    (UPPER_STEP_RADIUS, z_top),
    (HOLE_RADIUS, z_top),
    (HOLE_RADIUS, 0),
]
part = s3d.revolve("ParametricSteppedPart", profile)