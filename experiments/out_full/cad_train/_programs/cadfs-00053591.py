import sand3d as s3d

OUTER_RADIUS = 1 * 1.0
INNER_RADIUS = 0.5 * 1.0
EXTRUSION_DEPTH = 2.5 * 1.0
SEGMENT_COUNT = 32

annulus = s3d.tube("AnnularExtrusion", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, EXTRUSION_DEPTH)
annulus = s3d.at(annulus, ry=90, x=-EXTRUSION_DEPTH / 2, z=OUTER_RADIUS)