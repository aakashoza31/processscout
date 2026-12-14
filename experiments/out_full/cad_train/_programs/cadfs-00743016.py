import sand3d as s3d
OUTER_RADIUS = 59.944
INNER_RADIUS = 1.5875
EXTRUSION_OFFSET = 25.4
THICKNESS = 1.2
SEGMENTS = 256

plate = s3d.extrude("Annular disk", s3d.circle(2 * OUTER_RADIUS), THICKNESS)
s3d.hole(plate, 2 * INNER_RADIUS)
s3d.transform(plate, x=-THICKNESS / 2, z=OUTER_RADIUS, ry=90)