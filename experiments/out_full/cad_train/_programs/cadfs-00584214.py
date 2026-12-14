import sand3d as s3d

THICKNESS = 2.54
OUTER_RADIUS = 31.369
SLOT_RADIUS = 2.54
SLOT_END_Y = -5.35
SLOT_CX = -3.683

# Outline run coordinates and arc angles, rounded to 0.01 mm and 0.01 degree.
OUTLINE_RUNS = [
    s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=-92.09, end=176.75),
    s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=176.75, end=183.25),
    s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=183.25, end=258.56),
    (-6.22, SLOT_END_Y),
    s3d.arc(center=(SLOT_CX, SLOT_END_Y), r=SLOT_RADIUS, start=180, end=360),
    (-1.14, -31.35),
]
profile = s3d.poly(OUTLINE_RUNS)
part = s3d.extrude("profile", profile, THICKNESS)