import sand3d as s3d

RADIUS = 24.09
HEIGHT = 24.09
DEPTH = 304.8

cone = s3d.extrude("DraftedExtrusion", s3d.circle(RADIUS * 2), HEIGHT, taper=45)
s3d.transform(cone, z=HEIGHT, rx=180)