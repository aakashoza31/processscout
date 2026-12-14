import sand3d as s3d

BEAM_LENGTH = 80.0
FLANGE_WIDTH = 30.0
FLANGE_THICKNESS = 5.0
WEB_HEIGHT = 40.0
FILLET_RADIUS = 1.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
CHAMFER_DISTANCE = 0.5

beam = s3d.extrude("beam", s3d.rect(FLANGE_WIDTH, FLANGE_THICKNESS, r=FILLET_RADIUS), BEAM_LENGTH, on=s3d.Frame((0, 0, FLANGE_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1)))
beam = s3d.hole(beam, HOLE_DIAMETER, on=[s3d.Frame((HOLE_SPACING, 0, FLANGE_THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1)), s3d.Frame((2 * HOLE_SPACING, 0, FLANGE_THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1))])
beam = s3d.chamfer(beam, CHAMFER_DISTANCE, edges="top bottom")
beam = s3d.transform(beam, x=-BEAM_LENGTH / 2)