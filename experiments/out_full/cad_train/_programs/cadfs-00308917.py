import sand3d as s3d
OUTER_RADIUS = 11.6
INNER_RADIUS = 2.1
THICKNESS = 1.0
plate = s3d.tube("AnnularPlate", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, THICKNESS)
