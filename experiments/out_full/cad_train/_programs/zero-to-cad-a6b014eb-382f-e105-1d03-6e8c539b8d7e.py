import sand3d as s3d

MAJOR_AXIS = 70.0
MINOR_AXIS = 50.0
FLANGE_THICKNESS = 8.0
TAB_LENGTH = 20.0
TAB_WIDTH = 12.0
TAB_OVERLAP = 2.0
CHAMFER_SIZE = 3.0
HOLE_DIAMETER = 4.0

flange = s3d.extrude("Flange", s3d.ellipse(MAJOR_AXIS, MINOR_AXIS), FLANGE_THICKNESS)
s3d.chamfer(flange, CHAMFER_SIZE, edges="top", angle=45)
tab_center_offset = MAJOR_AXIS / 2 + (TAB_LENGTH - TAB_OVERLAP) / 2
tabs = s3d.at(s3d.box("Tab", TAB_LENGTH, TAB_WIDTH, FLANGE_THICKNESS), on=[s3d.Frame((tab_center_offset, 0, 0)), s3d.Frame((-tab_center_offset, 0, 0))])
s3d.join(flange, tabs)
s3d.hole(flange, HOLE_DIAMETER, on=[s3d.Frame((tab_center_offset, 0, 0)), s3d.Frame((-tab_center_offset, 0, 0))])