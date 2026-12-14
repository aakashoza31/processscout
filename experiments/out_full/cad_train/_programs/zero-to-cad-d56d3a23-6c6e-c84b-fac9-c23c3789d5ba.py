import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 8.0
FLANGE_THICKNESS = 3.0
CHAMFER_DISTANCE = 0.5
LIP_LENGTH = 20.0
LIP_HEIGHT = 6.0
LIP_THICKNESS = 4.0
INSERT_DIAMETER = 6.0
INSERT_DEPTH = 10.0

inner_length = PLATE_LENGTH - 2 * FLANGE_THICKNESS
inner_width = PLATE_WIDTH - 2 * FLANGE_THICKNESS
inner_height = PLATE_THICKNESS - 2 * FLANGE_THICKNESS
base = s3d.extrude("FlangedBase", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS, both=True)
base = s3d.at(base, y=-LIP_THICKNESS / 2, z=PLATE_THICKNESS / 2)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=45)
cavity = s3d.extrude("ShellCavity", s3d.rect(inner_length, inner_width), inner_height, both=True)
cavity = s3d.at(cavity, y=-LIP_THICKNESS / 2, z=PLATE_THICKNESS / 2)
s3d.cut(base, cavity)
lip = s3d.extrude("FrontLip", s3d.poly([(0, 0), (LIP_LENGTH, 0), (LIP_LENGTH + 2, LIP_HEIGHT / 2), (LIP_LENGTH, LIP_HEIGHT), (0, LIP_HEIGHT)]), LIP_THICKNESS, both=True)
lip = s3d.at(lip, rx=90, y=PLATE_WIDTH / 2, z=PLATE_THICKNESS / 2)
s3d.join(base, lip)
s3d.hole(base, INSERT_DIAMETER, depth=INSERT_DEPTH, on=s3d.Frame((0, 0, PLATE_THICKNESS)) )