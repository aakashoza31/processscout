import sand3d as s3d
BEAM_LENGTH = 80.0
FLANGE_WIDTH = 30.0
WEB_HEIGHT = 60.0
FLANGE_THICKNESS = 5.0
WEB_THICKNESS = 4.0
FILLET_RADIUS = 1.0
HOLE_DIAMETER = 4.0
NUM_HOLES = 4
HOLE_SPACING = BEAM_LENGTH / (NUM_HOLES + 1)
beam = s3d.extrude("Beam", s3d.poly([(-17, -30), (-13, -30), (-13, -25), (17, -25), (17, 25), (-13, 25), (-13, 30), (-17, 30)]), BEAM_LENGTH)
s3d.fillet(beam, FILLET_RADIUS, edges="side")
s3d.hole(beam, HOLE_DIAMETER, on=s3d.grid(1, NUM_HOLES, 0, HOLE_SPACING, on=s3d.Frame((17, 0, 40), normal=(1, 0, 0))))