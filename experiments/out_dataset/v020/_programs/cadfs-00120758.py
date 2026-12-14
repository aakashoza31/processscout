import sand3d as s3d

DEPTH = 10
P0_X = 0
P0_Y = 0
P1_X = -71.46
P1_Y = 120
P2_X = 28.54
P2_Y = 120
P3_X = 111.54
P3_Y = 0

plate = s3d.extrude("FilletedExtrusion", s3d.poly([(P0_X, P0_Y), (P1_X, P1_Y), (P2_X, P2_Y), (P3_X, P3_Y)]), DEPTH)
s3d.at(plate, x=-(P1_X + P3_X) / 2, y=-60)