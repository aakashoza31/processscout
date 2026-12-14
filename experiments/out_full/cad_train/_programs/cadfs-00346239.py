import sand3d as s3d

PLATE_WIDTH = 3302.0
PLATE_HEIGHT = 2362.2
SYMMETRIC_DEPTH = 2000.0
FILLET_RADIUS = 200.0

section = s3d.poly([
    (-PLATE_HEIGHT / 2, 0),
    (PLATE_HEIGHT / 2, 0),
    (PLATE_HEIGHT / 2, SYMMETRIC_DEPTH - FILLET_RADIUS),
    s3d.arc(center=(PLATE_HEIGHT / 2 - FILLET_RADIUS, SYMMETRIC_DEPTH - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90),
    (-PLATE_HEIGHT / 2, SYMMETRIC_DEPTH),
])
solid = s3d.extrude("ParametricSolid", section, PLATE_WIDTH, both=True)
s3d.transform(solid, rx=90, rz=90)
