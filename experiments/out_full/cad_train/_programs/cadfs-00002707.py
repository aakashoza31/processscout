import sand3d as s3d

OUTER_RADIUS = 177.0
HOLE_RADIUS = 4.5
HOLE_OFFSET = 127.2
THICKNESS = 25.0

plate = s3d.cylinder("Part", OUTER_RADIUS * 2, THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=[(-HOLE_OFFSET, 0), (HOLE_OFFSET, 0)])