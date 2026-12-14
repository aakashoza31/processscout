import sand3d as s3d

OUTER_RADIUS = 18.415
EXTRUSION_DEPTH = 9.652
HEX_X0 = 7.11
HEX_Y0 = -1.8
HEX_X1 = 2.0
HEX_Y1 = -7.06
HEX_X2 = -5.11
HEX_Y2 = -5.26
HEX_X3 = -7.11
HEX_Y3 = 1.8
HEX_X4 = -2.0
HEX_Y4 = 7.06
HEX_X5 = 5.11
HEX_Y5 = 5.26

ring = s3d.extrude("ExtrudedHexagonalRing", s3d.circle(2 * OUTER_RADIUS), EXTRUSION_DEPTH)
opening = s3d.extrude("hex opening", s3d.poly([(HEX_X5, HEX_Y5), (HEX_X4, HEX_Y4), (HEX_X3, HEX_Y3), (HEX_X2, HEX_Y2), (HEX_X1, HEX_Y1), (HEX_X0, HEX_Y0)]), EXTRUSION_DEPTH)
s3d.cut(ring, opening)