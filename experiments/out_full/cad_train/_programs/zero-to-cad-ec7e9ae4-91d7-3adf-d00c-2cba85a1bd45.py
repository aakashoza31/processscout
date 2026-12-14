import sand3d as s3d

CENTRAL_CYL_RADIUS = 12.0
CENTRAL_CYL_HEIGHT = 20.0
BEAM_HALF_LENGTH = 30.0
BEAM_WIDTH = 30.0
CLEARANCE_HOLE_DIAMETER = 6.0
CHAMFER_DISTANCE = 1.0

TOTAL_BEAM_LENGTH = BEAM_HALF_LENGTH * 2
beam = s3d.extrude("cross", s3d.rect(TOTAL_BEAM_LENGTH, BEAM_WIDTH), CENTRAL_CYL_HEIGHT)
beam_y = s3d.at(s3d.extrude("cross_y", s3d.rect(BEAM_WIDTH, TOTAL_BEAM_LENGTH), CENTRAL_CYL_HEIGHT))
s3d.join(beam, beam_y)
s3d.chamfer(beam, CHAMFER_DISTANCE, edges="side")
s3d.hole(beam, CLEARANCE_HOLE_DIAMETER, on=s3d.ring(4, BEAM_HALF_LENGTH, start=0, angle=360))