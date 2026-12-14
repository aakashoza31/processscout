import sand3d as s3d

INNER_RADIUS = 10
OUTER_RADIUS = 18
TUBE_LENGTH = 50.8
BORE_LENGTH = 76.2
TUBE_OFFSET = 21
INTERSECTION_FILLET_RADIUS = 5.08
END_FILLET_RADIUS = 3.556

TUBE_CENTRE_HEIGHT = OUTER_RADIUS
TUBE_A_BASE_Y = TUBE_LENGTH / 2
TUBE_B_BASE_X = -TUBE_LENGTH / 2
TUBE_B_HEIGHT = TUBE_CENTRE_HEIGHT + TUBE_OFFSET

tube_a = s3d.cylinder("tube_a", OUTER_RADIUS * 2, TUBE_LENGTH)
tube_a = s3d.at(tube_a, rx=90, y=TUBE_A_BASE_Y, z=TUBE_CENTRE_HEIGHT)
tube_b = s3d.cylinder("tube_b", OUTER_RADIUS * 2, TUBE_LENGTH)
tube_b = s3d.at(tube_b, ry=90, x=TUBE_B_BASE_X, z=TUBE_B_HEIGHT)
s3d.join(tube_a, tube_b)
bore_a = s3d.cylinder("bore_a", INNER_RADIUS * 2, BORE_LENGTH)
bore_a = s3d.at(bore_a, rx=90, y=BORE_LENGTH / 2, z=TUBE_CENTRE_HEIGHT)
s3d.cut(tube_a, bore_a)
bore_b = s3d.cylinder("bore_b", INNER_RADIUS * 2, BORE_LENGTH)
bore_b = s3d.at(bore_b, ry=90, x=-BORE_LENGTH / 2, z=TUBE_B_HEIGHT)
s3d.cut(tube_a, bore_b)
s3d.chamfer(tube_a, END_FILLET_RADIUS, edges="all", angle=20)