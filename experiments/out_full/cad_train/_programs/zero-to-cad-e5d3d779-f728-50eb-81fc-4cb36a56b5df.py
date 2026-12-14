import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
CAP_HEIGHT = 30.0
OUTER_FILLET_RADIUS = 3.0
CENTRAL_BORE_DIAMETER = 20.0
LATTICE_SPACING = 12.0
LATTICE_ROD_DIAMETER = 1.5

cap = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_HEIGHT)
s3d.fillet(cap, OUTER_FILLET_RADIUS, edges="top bottom")
s3d.hole(cap, CENTRAL_BORE_DIAMETER, on=(0, 0))
s3d.hole(cap, LATTICE_ROD_DIAMETER, on=[(-23, -23), (-23, -11), (-23, 1), (-23, 13), (-23, 25), (-11, -35), (-11, -23), (-11, -11), (-11, 1), (-11, 13), (-11, 25)])
s3d.hole(cap, LATTICE_ROD_DIAMETER, on=[(1, -35), (1, -23), (1, -11), (1, 1), (1, 13), (1, 25), (13, -23), (13, -11), (13, 1), (13, 13), (13, 25)])
s3d.hole(cap, LATTICE_ROD_DIAMETER, on=[(25, -11), (25, 1), (25, 13)])
