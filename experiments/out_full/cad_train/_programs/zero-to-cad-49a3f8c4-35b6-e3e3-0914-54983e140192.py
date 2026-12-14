import sand3d as s3d

BACK_WIDTH = 80
BACK_HEIGHT = 50
BACK_THICKNESS = 5
BACK_HOLE_SPACING = 60
FRONT_WIDTH = 60
FRONT_HEIGHT = 50
FRONT_THICKNESS = 5
DEPTH = 20
RIB_THICKNESS = 4
RIB_DEPTH = 6
RIB_HEIGHT = 30
CHAMFER = 1.0
HOLE_DIAMETER = 4.5
HOLE_CSK_DIAMETER = 8.0
HOLE_CSK_ANGLE = 90

body = s3d.extrude("BracketBody", s3d.poly([(-BACK_WIDTH / 2, 10), (BACK_WIDTH / 2, 10), (FRONT_WIDTH / 2, -10), (-FRONT_WIDTH / 2, -10)]), BACK_HEIGHT)
s3d.chamfer(body, CHAMFER)
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_DEPTH, RIB_HEIGHT), x=-(BACK_WIDTH / 2 - RIB_THICKNESS / 2), y=10, z=10)
s3d.join(body, rib)
s3d.hole(body, HOLE_DIAMETER, depth=DEPTH + 2 * CHAMFER, csk=(HOLE_CSK_DIAMETER, HOLE_CSK_ANGLE), on=[s3d.Frame((-BACK_HOLE_SPACING / 2, -10, 25), normal=(0, 1, 0), up=(0, 0, 1)), s3d.Frame((BACK_HOLE_SPACING / 2, -10, 25), normal=(0, 1, 0), up=(0, 0, 1))])
s3d.hole(body, HOLE_DIAMETER, depth=DEPTH + 2 * CHAMFER, csk=(HOLE_CSK_DIAMETER, HOLE_CSK_ANGLE), on=s3d.Frame((0, 10, 25), normal=(0, -1, 0), up=(0, 0, 1)))