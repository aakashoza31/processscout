import sand3d as s3d

OUTER_WIDTH = 31.0
OUTER_DEPTH = 36.0
INNER_WIDTH = 27.0
INNER_DEPTH = 32.0
EXTRUDE_DEPTH = 44.0

outer = s3d.box("RectangularTube", OUTER_WIDTH, OUTER_DEPTH, EXTRUDE_DEPTH)
inner = s3d.at(s3d.box("opening", INNER_WIDTH, INNER_DEPTH, EXTRUDE_DEPTH), z=0)
s3d.cut(outer, inner)
s3d.at(outer, z=0)