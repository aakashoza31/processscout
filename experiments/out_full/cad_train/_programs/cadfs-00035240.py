import sand3d as s3d

HALF_SIDE = 25.4
SIDE = 2 * HALF_SIDE
DEPTH = 762

prism = s3d.box("RectangularExtrusion", SIDE, SIDE, DEPTH)