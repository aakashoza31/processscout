import sand3d as s3d

OUTER_RADIUS = 12.7
BORE_RADIUS = 10.795
TUBE_LENGTH = 25.4

tube = s3d.extrude("Tube", s3d.circle(OUTER_RADIUS * 2), TUBE_LENGTH)
s3d.hole(tube, BORE_RADIUS * 2)