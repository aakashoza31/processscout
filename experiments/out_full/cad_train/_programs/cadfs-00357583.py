import sand3d as s3d

OUTER_RADIUS = 11.1125
INNER_RADIUS = 10.2997
HEIGHT = 25.4

annulus = s3d.tube("Annular extrusion", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, HEIGHT)