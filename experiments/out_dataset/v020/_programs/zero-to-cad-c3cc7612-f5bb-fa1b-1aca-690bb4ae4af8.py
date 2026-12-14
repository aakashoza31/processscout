import sand3d as s3d

BASE_RADIUS = 40.0
BASE_HEIGHT = 12.0
LIP_THICKNESS = 5.0
LIP_OUTER_SIZE = 70.0
LIP_INNER_RADIUS = 30.0
HOLE_DIAMETER = 5.0
HOLE_RADIUS_POS = 35.0
CHAMFER_SIZE = 0.8

part = s3d.cylinder("Part", BASE_RADIUS * 2, BASE_HEIGHT)
lip = s3d.extrude("Lip", s3d.rect(LIP_OUTER_SIZE, LIP_OUTER_SIZE), LIP_THICKNESS)
lip = s3d.at(lip, z=BASE_HEIGHT)
s3d.join(part, lip)
s3d.hole(part, LIP_INNER_RADIUS * 2, depth=BASE_HEIGHT + LIP_THICKNESS, on=[s3d.Frame((0, 0, BASE_HEIGHT + LIP_THICKNESS))])
s3d.hole(part, HOLE_DIAMETER, on=s3d.ring(8, HOLE_RADIUS_POS))
s3d.chamfer(part, CHAMFER_SIZE, edges="top")