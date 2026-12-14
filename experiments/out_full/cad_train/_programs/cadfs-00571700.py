import sand3d as s3d

APOTHEM = 9.5
HEX_VERTEX_X = 10.97
HEX_HALF_WIDTH = 5.48
BODY_HEIGHT = 9.0
COLLAR_RADIUS = 9.5
COLLAR_HEIGHT = 3.0
BORE_RADIUS = 6.0
EDGE_CHAMFER = 0.3
COLLAR_ROUND = 0.5

body = s3d.extrude("Nut", s3d.polygon(6, 2 * HEX_VERTEX_X), BODY_HEIGHT)
s3d.chamfer(body, EDGE_CHAMFER, angle=30)
collar = s3d.at(s3d.cylinder("collar", 2 * COLLAR_RADIUS, COLLAR_HEIGHT), z=BODY_HEIGHT)
s3d.join(body, collar)
s3d.hole(body, 2 * BORE_RADIUS)
s3d.fillet(body, COLLAR_ROUND, edges="top")