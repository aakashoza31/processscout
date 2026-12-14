import sand3d as s3d

BEAM_LENGTH = 80.0
FLANGE_WIDTH = 50.0
FLANGE_THICKNESS = 8.0
WEB_HEIGHT = 60.0
WEB_THICKNESS = 6.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = FLANGE_THICKNESS - 1.0
HOLE_COUNT = 5
MARGIN_ALONG_LENGTH = 10.0
CHAMFER_DISTANCE = 1.0

half_width = FLANGE_WIDTH / 2
web_inner_x = half_width - WEB_THICKNESS / 2
profile = s3d.poly([(0, 0), (half_width, 0), (half_width, FLANGE_THICKNESS), (web_inner_x, FLANGE_THICKNESS), (web_inner_x, FLANGE_THICKNESS + WEB_HEIGHT), (half_width, FLANGE_THICKNESS + WEB_HEIGHT), (half_width, FLANGE_THICKNESS + WEB_HEIGHT + FLANGE_THICKNESS), (0, FLANGE_THICKNESS + WEB_HEIGHT + FLANGE_THICKNESS)])
beam = s3d.at(s3d.extrude("Beam", profile, BEAM_LENGTH), x=-half_width / 2, y=BEAM_LENGTH / 2, rx=90)
s3d.chamfer(beam, CHAMFER_DISTANCE, edges="side")
holes = s3d.grid(HOLE_COUNT, 1, (BEAM_LENGTH - 2 * MARGIN_ALONG_LENGTH) / (HOLE_COUNT - 1), 0).move(x=-half_width / 2, y=-BEAM_LENGTH / 2, z=0)
s3d.hole(beam, HOLE_DIAMETER, depth=HOLE_DEPTH + CHAMFER_DISTANCE, on=holes)