import sand3d as s3d

HORIZONTAL_LENGTH = 80.0
VERTICAL_LENGTH = 60.0
DEPTH = 30.0
THICKNESS = 8.0
RIB_OFFSET = 20.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 20.0
HOLE_CLEARANCE = 8.0
CBORE_DIAMETER = 12.0
CBORE_DEPTH = 4.0
CHAMFER = 1.0

bracket = s3d.extrude("Bracket", s3d.poly([(-45, -35), (-25, -35), (-25, -25), (45, -25), (45, 5), (-15, 5), (-15, 35), (-35, 35), (-35, -15), (-45, -15)], chamfer=CHAMFER), THICKNESS)