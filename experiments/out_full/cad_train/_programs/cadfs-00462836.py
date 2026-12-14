import sand3d as s3d

OUTER_RADIUS = 7.5
INNER_RADIUS = 5.0
HEIGHT = 5.0
FILLET_RADIUS = 5.0

solid = s3d.revolve("FilletedSolid", [(0, 0), (OUTER_RADIUS - FILLET_RADIUS, 0), s3d.arc(center=(OUTER_RADIUS - FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=-90, end=0), (OUTER_RADIUS, HEIGHT), (0, HEIGHT)])