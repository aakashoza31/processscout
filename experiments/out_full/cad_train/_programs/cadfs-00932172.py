import sand3d as s3d

RADIUS = 38.1
EXTRUSION_DEPTH = 10.16
OFFSET_DISTANCE = 25.4
FILLET_RADIUS = 2.54

profile = s3d.poly([
    (0, 0),
    (RADIUS, 0),
    (RADIUS, EXTRUSION_DEPTH - FILLET_RADIUS),
    s3d.arc(center=(RADIUS - FILLET_RADIUS, EXTRUSION_DEPTH - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90),
    (0, EXTRUSION_DEPTH),
])
s3d.revolve("FilletedDisc", profile)