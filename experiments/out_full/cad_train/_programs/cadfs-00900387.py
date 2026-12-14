import sand3d as s3d
INNER_RADIUS = 4.0
OUTER_RADIUS = 9.5
THICKNESS = 3.0
AXIAL_OFFSET = 25.0
FILLET_RADIUS = 1.0
ring = s3d.extrude("FilletedRing", s3d.circle(OUTER_RADIUS * 2), THICKNESS)
s3d.hole(ring, INNER_RADIUS * 2)
s3d.fillet(ring, FILLET_RADIUS, edges="top bottom")