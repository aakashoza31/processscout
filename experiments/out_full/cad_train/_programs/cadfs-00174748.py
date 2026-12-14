import sand3d as s3d

FLAT_HALF_HEIGHT = 2.7
HEX_HALF_WIDTH = 1.56
HEX_TIP_WIDTH = 3.12
BORE_RADIUS = 1.95
EXTRUDE_DEPTH = 7.0

body = s3d.extrude("Hexagonal_prism", s3d.polygon(6, HEX_TIP_WIDTH * 2), EXTRUDE_DEPTH)
s3d.hole(body, BORE_RADIUS * 2)
