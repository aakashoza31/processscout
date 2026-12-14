import sand3d as s3d

OUTER_RADIUS = 54.5
INNER_RADIUS = 27.0
HOLE_RADIUS = 3.25
HOLE_OFFSET = 34.0
THICKNESS = 1.5
EXTRUSION_OFFSET = 25.0

plate = s3d.cylinder("AnnularPlate", 2 * OUTER_RADIUS, THICKNESS)
s3d.hole(plate, 2 * INNER_RADIUS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(2, 1, 2 * HOLE_OFFSET, 0))