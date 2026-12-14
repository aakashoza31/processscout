import sand3d as s3d

OUTER_RADIUS = 46.81
INNER_RADIUS = 39.45
LENGTH = 100

annulus = s3d.tube("Extruded annulus", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, LENGTH)