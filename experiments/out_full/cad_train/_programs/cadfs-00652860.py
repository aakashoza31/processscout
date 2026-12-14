import sand3d as s3d

OUTER_RADIUS = 40.0
BORE_RADIUS = 20.0
BASE_BOTTOM = 25.0
BASE_DEPTH = 85.0
COLLAR_RADIUS = 33.06
COLLAR_DEPTH = 12.0
FILLET_RADIUS = 5.0

base_top = BASE_DEPTH
collar_bottom = base_top - COLLAR_DEPTH / 2
collar_top = base_top + COLLAR_DEPTH / 2
section = s3d.poly([
    (BORE_RADIUS, 0),
    (OUTER_RADIUS - FILLET_RADIUS, 0),
    s3d.arc(center=(OUTER_RADIUS - FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=-90, end=0),
    (OUTER_RADIUS, base_top),
    (COLLAR_RADIUS, collar_bottom),
    (COLLAR_RADIUS, collar_top - FILLET_RADIUS),
    s3d.arc(center=(COLLAR_RADIUS - FILLET_RADIUS, collar_top - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90),
    (BORE_RADIUS + FILLET_RADIUS, collar_top),
    s3d.arc(center=(BORE_RADIUS + FILLET_RADIUS, collar_top - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=180),
    (BORE_RADIUS, 0),
])
s3d.revolve("FinishedPart", section)