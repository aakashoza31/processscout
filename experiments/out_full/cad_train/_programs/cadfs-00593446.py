import sand3d as s3d
BAR_DEPTH = 5
BAR_OFFSET = 25
BAR_RADIUS = 5
HOLE_DIAMETER = 2
LEFT_CENTER_X = -17.84
RIGHT_CENTER_X = 12.96
CENTER_Y = 0

# Shift the two source hole centres by the capsule bounding-box midpoint.
BOX_CENTER_X = (LEFT_CENTER_X + RIGHT_CENTER_X) / 2
LEFT_X = LEFT_CENTER_X - BOX_CENTER_X
RIGHT_X = RIGHT_CENTER_X - BOX_CENTER_X
body = s3d.extrude("capsule", s3d.poly([s3d.arc(center=(RIGHT_X, CENTER_Y), r=BAR_RADIUS, start=-90, end=90), s3d.arc(center=(LEFT_X, CENTER_Y), r=BAR_RADIUS, start=90, end=270)]), BAR_DEPTH)
s3d.hole(body, HOLE_DIAMETER, on=[(LEFT_X, CENTER_Y), (RIGHT_X, CENTER_Y)])