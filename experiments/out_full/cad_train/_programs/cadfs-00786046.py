import sand3d as s3d
OUTER_RADIUS = 115
INNER_RADIUS = 70
THICKNESS = 20
HOLE_RADIUS = 3.7625
PITCH_RADIUS = 92.5
HOLE_COUNT = 2
SEGMENTS = 256

plate = s3d.extrude("Ring", s3d.circle(OUTER_RADIUS * 2), THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=[( -70.86, 59.46), (-46.25, -80.11)])
s3d.hole(plate, INNER_RADIUS * 2)
