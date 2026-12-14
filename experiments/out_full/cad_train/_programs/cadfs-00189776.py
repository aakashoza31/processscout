import sand3d as s3d

OUTER_DIAMETER = 9.75
INNER_DIAMETER = 2.5
DEPTH = 5.4

ring = s3d.tube("ExtrudedRing", OUTER_DIAMETER, INNER_DIAMETER, DEPTH)
