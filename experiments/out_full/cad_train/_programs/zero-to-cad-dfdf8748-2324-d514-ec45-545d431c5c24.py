import sand3d as s3d

LEG_LENGTH = 60.0
LEG_HEIGHT = 60.0
THICKNESS_X = 8.0
THICKNESS_Y = 12.0
EXTRUDE_DEPTH = 30.0
CHAMFER_DIST = 1.0
HOLE_DIA = 10.0
BLIND_HOLE_DEPTH = 20.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 10.0
RIB_CUT_DEPTH = 10.0
POCKET_WIDTH = 12.0
POCKET_DEPTH = 8.0

part = s3d.extrude("L_profile", s3d.poly([(-30, -30), (-30, 30), (18, 30), (18, -22), (30, -22), (30, -30)], chamfer=CHAMFER_DIST), EXTRUDE_DEPTH)
s3d.hole(part, HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=s3d.Frame((-30, -26, 15), normal=(1, 0, 0), up=(0, 0, 1)))