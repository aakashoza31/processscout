import sand3d as s3d

VERTICAL_LEG_LENGTH = 60.0
HORIZONTAL_LEG_LENGTH = 80.0
LEG_WIDTH = 12.0
SHEET_THICKNESS = 5.0
HOLE_DIAMETER = 6.0
HOLE_MARGIN = 8.0
HOLE_SPACING = 20.0
HOLE_ROWS = 2
RIB_WIDTH = 4.0
RIB_EXTENSION = 3.0
CHAMFER_DISTANCE = 2.0

base = s3d.at(s3d.extrude("LBracketBase", s3d.poly([(-12, -36), (0, -36), (0, 24), (10, 24), (12, 26), (12, 34), (10, 36), (-12, 36)]), SHEET_THICKNESS), z=1.5)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, VERTICAL_LEG_LENGTH, RIB_EXTENSION + SHEET_THICKNESS), x=2, y=-6, z=0)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(1, HOLE_ROWS, 0, HOLE_SPACING).move(x=-6, y=-18))