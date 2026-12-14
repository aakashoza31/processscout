import sand3d as s3d

OUTER_RADIUS = 32
INNER_RADIUS = 20
HEIGHT = 95

ring = s3d.tube("AnnularExtrusion", OUTER_RADIUS * 2, INNER_RADIUS * 2, HEIGHT)
