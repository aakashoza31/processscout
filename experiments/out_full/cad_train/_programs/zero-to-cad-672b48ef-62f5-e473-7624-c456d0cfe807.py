import sand3d as s3d

HORIZONTAL_LEG_LENGTH = 70.0
VERTICAL_LEG_HEIGHT = 60.0
LEG_THICKNESS = 30.0
CHAMFER_RADIUS = 10.0
COUNTERBORE_DIAMETER = 8.5
COUNTERBORE_TIP_DIAMETER = 5.5
COUNTERBORE_DEPTH = 8.0
THREADED_HOLE_DIAMETER = 4.3
GUSSET_SIZE = 30.0
MOUNTING_TAB_HOLE_DIA = 5.0
MOUNTING_TAB_HOLE_SPACING = 30.0

bracket = s3d.extrude("LBracket", s3d.poly([(-35, -30), (35, -30), (35, 0), (-5, 0), (-5, 30), (-35, 30)]), LEG_THICKNESS)
s3d.chamfer(bracket, CHAMFER_RADIUS)
s3d.hole(bracket, COUNTERBORE_TIP_DIAMETER, on=s3d.Frame((35, -15, 15), normal=(1, 0, 0)), cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
s3d.hole(bracket, THREADED_HOLE_DIAMETER, on=s3d.Frame((-20, -15, 30), normal=(1, 0, 0)))
s3d.hole(bracket, MOUNTING_TAB_HOLE_DIA, on=s3d.Frame((-20, 0, 15), normal=(0, -1, 0)))
s3d.hole(bracket, MOUNTING_TAB_HOLE_DIA, on=s3d.Frame((20, 0, 15), normal=(0, -1, 0)))