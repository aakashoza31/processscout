import sand3d as s3d

BEAM_LENGTH = 80.0
BEAM_HEIGHT = 44.0
BEAM_WIDTH = 45.0
CHAMFER_SIZE = 2.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 30.0

beam = s3d.box("Beam", BEAM_WIDTH, BEAM_LENGTH, BEAM_HEIGHT)
s3d.chamfer(beam, CHAMFER_SIZE, edges="side")
s3d.chamfer(beam, CHAMFER_SIZE, edges="top")
s3d.hole(beam, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING))