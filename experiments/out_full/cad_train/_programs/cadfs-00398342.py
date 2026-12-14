import sand3d as s3d

THICKNESS = 32.004
HOLE_DIAMETER = 25.4
HEX_VERTEX_X = 65.04
HEX_VERTEX_Y = 37.55
HEX_TIP_Y = 75.1

# Sketch centres of the nine equally sized through-holes, in millimetres.
HOLE_CENTRES = [(-18.48, 43.05), (16.14, 40.94), (34.86, 22.23), (48.19, 0), (0, -40.24), (-30.41, -19.18), (-49.60, 0), (-35.09, 21.06), (31.82, -20.12)]

plate = s3d.extrude("HexPlate", s3d.poly([(HEX_VERTEX_X, HEX_VERTEX_Y), (HEX_VERTEX_X, -HEX_VERTEX_Y), (0, -HEX_TIP_Y), (-HEX_VERTEX_X, -HEX_VERTEX_Y), (-HEX_VERTEX_X, HEX_VERTEX_Y), (0, HEX_TIP_Y)]), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=HOLE_CENTRES)