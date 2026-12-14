import sand3d as s3d

TOP_HEIGHT = 21
BASE_HEIGHT = 0
EXTRUSION_DEPTH = 50
OUTER_RIGHT = 10
OUTER_LEFT = -10
UPPER_LEFT = -5
UPPER_STEP_LEFT = -3
UPPER_STEP_RIGHT = 8
SLOT_LEFT = -6
SLOT_RIGHT = 6
SLOT_BOTTOM_LEFT = -0.5
SLOT_BOTTOM_RIGHT = 0.5
SLOT_TOP = 6
LOWER_STEP = 5
FILLET_RADIUS = 2

profile = s3d.poly([
    (OUTER_RIGHT, BASE_HEIGHT),
    (OUTER_RIGHT, TOP_HEIGHT - FILLET_RADIUS),
    s3d.arc(center=(UPPER_STEP_RIGHT, TOP_HEIGHT - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90),
    (UPPER_STEP_LEFT, TOP_HEIGHT),
    s3d.arc(center=(UPPER_STEP_LEFT, TOP_HEIGHT - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=180),
    (UPPER_LEFT, 18),
    s3d.arc(center=(UPPER_STEP_LEFT, 18), r=FILLET_RADIUS, start=180, end=270),
    (-2, 16),
    s3d.arc(center=(0, 16), r=FILLET_RADIUS, start=180, end=270),
    (0, 13),
    s3d.arc(center=(0, 11), r=FILLET_RADIUS, start=90, end=180),
    (-8, 11),
    s3d.arc(center=(-8, 9), r=FILLET_RADIUS, start=90, end=180),
    (OUTER_LEFT, BASE_HEIGHT),
    (SLOT_BOTTOM_LEFT, BASE_HEIGHT),
    (SLOT_BOTTOM_LEFT, LOWER_STEP),
    (SLOT_LEFT, LOWER_STEP),
    (SLOT_LEFT, SLOT_TOP),
    (SLOT_RIGHT, SLOT_TOP),
    (SLOT_RIGHT, LOWER_STEP),
    (SLOT_BOTTOM_RIGHT, LOWER_STEP),
    (SLOT_BOTTOM_RIGHT, BASE_HEIGHT),
])
part = s3d.extrude("ParametricExtrusion", profile, EXTRUSION_DEPTH, both=True)
s3d.transform(part, rx=90)