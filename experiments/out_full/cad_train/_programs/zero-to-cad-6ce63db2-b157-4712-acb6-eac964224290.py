import sand3d as s3d
LEG_LENGTH = 80.0
LEG_WIDTH = 20.0
LEG_THICKNESS = 6.0
EXTRUDE_LENGTH = 30.0
POCKET_WIDTH = 12.0
POCKET_DEPTH = 6.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 30.0
CHAMFER = 0.5
part = s3d.extrude("Part", s3d.poly([(-13, -40), (7, -40), (7, 20), (13, 20), (13, 40), (-13, 40)]), EXTRUDE_LENGTH)
s3d.chamfer(part, CHAMFER)
s3d.pocket(part, s3d.rect(POCKET_WIDTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=s3d.Frame((-3, -30, EXTRUDE_LENGTH), normal=(0, 0, 1)))
s3d.hole(part, HOLE_DIAMETER, on=s3d.Frame((0, LEG_LENGTH / 2 + HOLE_OFFSET - LEG_LENGTH / 2, EXTRUDE_LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1)) )