import sand3d as s3d
OUTER_DIAMETER = 70.0
HOUSING_LENGTH = 80.0
BORE_DIAMETER = 40.0
SEAL_POCKET_DIAMETER = 48.0
SEAL_POCKET_DEPTH = 15.0
CLEARANCE_HOLE_DIAMETER = 8.0
CLEARANCE_HOLE_OFFSET = 20.0
INNER_FILLET_RADIUS = 2.0
EDGE_CHAMFER = 1.0

housing = s3d.cylinder("housing", OUTER_DIAMETER, HOUSING_LENGTH)
s3d.hole(housing, BORE_DIAMETER)
s3d.hole(housing, SEAL_POCKET_DIAMETER, depth=SEAL_POCKET_DEPTH, on=s3d.Frame((0, 0, HOUSING_LENGTH)))
radial_hole = s3d.at(s3d.cylinder("radial hole tool", CLEARANCE_HOLE_DIAMETER, OUTER_DIAMETER * 3), x=0, y=0, z=CLEARANCE_HOLE_OFFSET, ry=90)
s3d.cut(housing, radial_hole)
s3d.chamfer(housing, EDGE_CHAMFER, edges="all", angle=20)