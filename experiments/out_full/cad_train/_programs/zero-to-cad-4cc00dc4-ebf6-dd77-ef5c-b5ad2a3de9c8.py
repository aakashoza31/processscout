import sand3d as s3d

PLATE_DIAMETER = 80.0
PLATE_THICKNESS = 8.0
TAB_WIDTH = 10.0
TAB_LENGTH = 30.0
TAB_THICKNESS = 4.0
CHAMFER_SIZE = 1.0
DOME_RADIUS = 12.0
DOME_DEPTH = 4.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 5.0
HOLE_PATTERN_RADIUS = 30.0

plate = s3d.cylinder("BasePlate", PLATE_DIAMETER, PLATE_THICKNESS)
tab = s3d.extrude("Tab", s3d.rect(TAB_WIDTH, TAB_LENGTH), TAB_THICKNESS)
tab = s3d.chamfer(tab, CHAMFER_SIZE, angle=45)
tab = s3d.at(tab, x=PLATE_DIAMETER / 2 - TAB_WIDTH / 2, z=PLATE_THICKNESS)
s3d.join(plate, tab)
dome = s3d.at(s3d.sphere("DomeCutter", DOME_RADIUS * 2), z=PLATE_THICKNESS / 2 - DOME_RADIUS)
s3d.cut(plate, dome)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(6, HOLE_PATTERN_RADIUS))