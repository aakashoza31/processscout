import sand3d as s3d

CIRCUMRADIUS = 66.16
EXTRUSION_DEPTH = 101.6
SIDE_COUNT = 8

prism = s3d.extrude("OctagonalPrism", s3d.polygon(SIDE_COUNT, 2 * CIRCUMRADIUS), EXTRUSION_DEPTH)