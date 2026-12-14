import sand3d as s3d

CAP_OUTER_DIAMETER = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 4.0
TOP_THICKNESS = 2.0
CHAMFER_DISTANCE = 1.0
KEYWAY_WIDTH = 12.0
KEYWAY_DEPTH = 6.0
KEYWAY_LENGTH = 30.0
FIN_COUNT = 8
FIN_HEIGHT = 10.0
FIN_THICKNESS = 3.0
FIN_RADIAL_EXTENSION = 5.0
FIN_OVERLAP = 0.5

outer_radius = CAP_OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
cavity_height = CAP_HEIGHT - TOP_THICKNESS
cap = s3d.cylinder("cap", CAP_OUTER_DIAMETER, CAP_HEIGHT)
s3d.cut(cap, s3d.at(s3d.cylinder("cavity", inner_radius * 2, cavity_height + 2 * CHAMFER_DISTANCE), z=TOP_THICKNESS))
s3d.chamfer(cap, CHAMFER_DISTANCE, angle=30)
keyway = s3d.box("keyway", KEYWAY_DEPTH, KEYWAY_LENGTH, KEYWAY_WIDTH)
keyway = s3d.at(keyway, x=outer_radius - KEYWAY_DEPTH / 2, z=CAP_HEIGHT - TOP_THICKNESS - KEYWAY_WIDTH)
s3d.cut(cap, keyway)
fin_center_radius = outer_radius - FIN_OVERLAP + FIN_RADIAL_EXTENSION / 2
fin = s3d.box("fin", FIN_RADIAL_EXTENSION, FIN_THICKNESS, FIN_HEIGHT)
fins = s3d.at(fin, on=s3d.ring(FIN_COUNT, fin_center_radius), z=TOP_THICKNESS)
s3d.join(cap, fins)