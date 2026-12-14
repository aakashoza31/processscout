import sand3d as s3d

LEG_LONG = 80.0
LEG_SHORT = 60.0
THICKNESS = 6.0
EXTRUDE_LEN = 20.0
FILLET_RAD = 0.4
CHAMFER_DIST = 0.5
HOLE_DIA = 4.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 4.0
POCKET_OFFSET = 20.0

bracket = s3d.extrude("L_bracket", s3d.poly([(0, 0), (LEG_LONG, 0), (LEG_LONG, THICKNESS), (THICKNESS, THICKNESS), (THICKNESS, LEG_SHORT), (0, LEG_SHORT)]), EXTRUDE_LEN)
s3d.transform(bracket, x=-LEG_LONG / 2, y=-LEG_SHORT / 2)
s3d.chamfer(bracket, CHAMFER_DIST, angle=30)
s3d.hole(bracket, HOLE_DIA, on=s3d.Frame((0, -LEG_SHORT / 2, EXTRUDE_LEN / 2), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.hole(bracket, HOLE_DIA, on=s3d.Frame((-LEG_LONG / 2, 0, EXTRUDE_LEN / 2), normal=(-1, 0, 0), up=(0, 0, 1)))
pocket_height = EXTRUDE_LEN - 2 * POCKET_OFFSET
pocket = s3d.box("pocket_tool", POCKET_WIDTH, POCKET_DEPTH + THICKNESS, pocket_height)
pocket = s3d.at(pocket, x=POCKET_OFFSET - LEG_LONG / 2, y=THICKNESS / 2 - LEG_SHORT / 2, z=EXTRUDE_LEN / 2)
s3d.cut(bracket, pocket)