import sand3d as s3d

OUTER_RADIUS = 15.875
HOLE_RADIUS = 4.7625
HOLE_OFFSET = 6.985
THICKNESS = 6.35

part = s3d.cylinder("Part", OUTER_RADIUS * 2, THICKNESS)
s3d.hole(part, HOLE_RADIUS * 2, on=s3d.grid(2, 1, HOLE_OFFSET * 2))