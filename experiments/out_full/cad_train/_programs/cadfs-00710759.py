import sand3d as s3d

OUTER_RADIUS = 21.75
EXTRUSION_DEPTH = 3
EXTRUSION_OFFSET = 25
FILLET_RADIUS = 3

profile = s3d.poly([(0, 0), (OUTER_RADIUS, 0), s3d.arc(center=(OUTER_RADIUS - FILLET_RADIUS, 0), r=FILLET_RADIUS, start=0, end=90), (0, EXTRUSION_DEPTH)])
disk = s3d.revolve("FilletedDisk", profile)
