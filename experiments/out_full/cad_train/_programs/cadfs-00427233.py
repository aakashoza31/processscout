import sand3d as s3d

DIAMETER = 76.2
DEPTH = 31.75
FILLET_RADIUS = 5.08

RADIUS = DIAMETER / 2
BOTTOM_FLAT_RADIUS = RADIUS - FILLET_RADIUS

body = s3d.revolve("FilletedCylinder", s3d.poly([
    (0, 0),
    (BOTTOM_FLAT_RADIUS, 0),
    s3d.arc(center=(BOTTOM_FLAT_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=-90, end=0),
    (RADIUS, DEPTH),
    (0, DEPTH),
]))