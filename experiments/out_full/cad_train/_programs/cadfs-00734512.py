import sand3d as s3d
OUTER_RADIUS = 25.0
HEX_FLAT_HALF_WIDTH = 13.5
HEX_VERTEX_Y = 15.59
HEX_SIDE_Y = 7.79
EXTRUSION_OFFSET = 25.4
EXTRUSION_DEPTH = 6.35
CIRCLE_SEGMENTS = 128

ring = s3d.cylinder("Extruded ring", OUTER_RADIUS * 2, EXTRUSION_DEPTH)
hex_cutter = s3d.at(s3d.extrude("Hexagonal cutter", s3d.polygon(6, HEX_VERTEX_Y * 2), EXTRUSION_DEPTH), rz=90)
ring = s3d.cut(ring, hex_cutter)
