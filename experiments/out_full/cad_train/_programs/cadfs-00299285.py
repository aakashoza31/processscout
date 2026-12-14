import sand3d as s3d

END_OFFSET = 82.55
HALF_WIDTH = 19.0
THICKNESS = 8.0
HOLE_RADIUS = 7.0
COUNTERBORE_RADIUS = 11.25
COUNTERBORE_DEPTH = 1.0
EDGE_CHAMFER = 0.5

plate = s3d.extrude("CapsulePlate", s3d.rect(2 * END_OFFSET, 2 * HALF_WIDTH), THICKNESS)
right_end = s3d.at(s3d.cylinder("RightEnd", 2 * HALF_WIDTH, THICKNESS), x=END_OFFSET)
s3d.join(plate, right_end)
left_notch = s3d.at(s3d.cylinder("LeftNotch", 2 * HALF_WIDTH, THICKNESS), x=-END_OFFSET)
s3d.cut(plate, left_notch)
s3d.hole(plate, 2 * HOLE_RADIUS, on=(END_OFFSET, 0))
s3d.chamfer(plate, EDGE_CHAMFER, edges="all", angle=30)