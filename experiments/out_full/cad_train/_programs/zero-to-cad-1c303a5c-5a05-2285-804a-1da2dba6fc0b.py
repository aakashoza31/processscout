import sand3d as s3d
BEAM_LENGTH = 80.0
OVERALL_HEIGHT = 50.0
FLANGE_WIDTH = 30.0
WEB_THICKNESS = 5.0
FLANGE_THICKNESS = 8.0
FILLET_RADIUS = 0.8
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 6.0
beam = s3d.extrude("Beam", s3d.poly([(-15, -17), (15, -25), (15, -17), (-10, -17), (-10, 17), (15, 17), (15, 25), (-15, 17)]), BEAM_LENGTH)
s3d.hole(beam, HOLE_DIAMETER, on=s3d.Frame((-15, 0, 0), normal=(0, 1, 0)), depth=BEAM_LENGTH * 1.05)