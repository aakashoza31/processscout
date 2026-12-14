import sand3d as s3d

SIDE = 42.0
THICKNESS = 12.0
OUTER_CORNER_RADIUS = 3.0
HOLE_RADIUS = 1.6
HOLE_OFFSET = 15.5
CENTER_HOLE_RADIUS = 14.0

plate = s3d.extrude("plate", s3d.rect(SIDE, SIDE, r=OUTER_CORNER_RADIUS), THICKNESS)
s3d.hole(plate, CENTER_HOLE_RADIUS * 2)
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.grid(2, 2, HOLE_OFFSET * 2, HOLE_OFFSET * 2))