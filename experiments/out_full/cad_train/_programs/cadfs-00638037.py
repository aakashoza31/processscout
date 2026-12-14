import sand3d as s3d
import math

RADIUS = 5.0
DEPTH = 5
FILLET_RADIUS = 5

profile = s3d.poly([(0, 0), (RADIUS, 0), s3d.arc(center=(RADIUS - FILLET_RADIUS, 0), r=FILLET_RADIUS, start=0, end=90), (0, DEPTH)])
body = s3d.revolve("RoundedExtrusion", profile)
