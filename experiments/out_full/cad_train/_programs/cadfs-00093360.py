import sand3d as s3d

OUTER_RADIUS = 11.375
INNER_RADIUS = 8.875
FRONT_DEPTH = 3.0
BACK_DEPTH = 3.0
BEVEL_WIDTH = 0.35

ring = s3d.tube("AnnularProfile", OUTER_RADIUS * 2, INNER_RADIUS * 2, FRONT_DEPTH + BACK_DEPTH)
s3d.at(ring, z=0)
s3d.chamfer(ring, BEVEL_WIDTH, edges="top bottom")