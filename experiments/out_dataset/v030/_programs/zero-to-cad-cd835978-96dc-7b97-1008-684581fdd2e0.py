import sand3d as s3d

LEG_LONG = 80.0
LEG_SHORT = 60.0
LEG_WIDTH = 20.0
THICKNESS = 5.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 10.0
HOLE_START_OFFSET = 15.0
GUSSET_THICKNESS = 5.0
GUSSET_HEIGHT = 15.0
GUSSET_LENGTH = 5.0
CHAMFER_SIZE = 0.5
HOLE_COUNT = 5

outline = s3d.poly([(-42.5, -30), (37.5, -30), (37.5, -10), (-22.5, -10), (-22.5, 30), (-42.5, 30)])
base = s3d.extrude("LBracket", outline, THICKNESS)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(x=-47.5, y=-20))
gusset = s3d.at(s3d.box("gusset", GUSSET_LENGTH, GUSSET_THICKNESS, GUSSET_HEIGHT), x=40, y=-20, z=THICKNESS / 2)
s3d.join(base, gusset)