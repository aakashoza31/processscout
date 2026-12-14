import sand3d as s3d

LEG_LENGTH = 60.0
LEG_WIDTH = 30.0
THICKNESS = 8.0
GROOVE_WIDTH = 10.0
GROOVE_DEPTH = 4.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 15.0
HOLE_EDGE_MARGIN = 8.0
CHAMFER_SIZE = 1.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 12.0

base = s3d.extrude("L_section", s3d.poly([(-15, -15), (15, -15), (15, -7), (-7, -7), (-7, 15), (-15, 15)]), LEG_LENGTH)
s3d.chamfer(base, CHAMFER_SIZE)
pocket = s3d.at(s3d.box("End pocket", RIB_THICKNESS, RIB_HEIGHT, THICKNESS), x=-11, y=-11, z=LEG_LENGTH - THICKNESS)
s3d.cut(base, pocket)