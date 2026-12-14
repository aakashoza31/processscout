import sand3d as s3d

BEAM_LENGTH = 80.0
WEB_HEIGHT = 60.0
FLANGE_WIDTH = 40.0
FLANGE_THICKNESS = 6.0
WEB_THICKNESS = 4.0
CUTOUT_WIDTH = 20.0
CUTOUT_HEIGHT = 4.0
CUTOUT_DEPTH = 3.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 12.0
HOLE_COUNT = 3

SECTION_A = [(0, -30), (2, -30), (2, -3), (20, -3), (20, 1), (6, 1), (6, 24), (20, 24), (20, 30), (0, 30)]
SECTION_B = [(-20, 30), (-20, 24), (-6, 24), (-6, 1), (-20, 1), (-20, -3), (-2, -3), (-2, -30), (0, -30)]
beam = s3d.extrude("Beam", s3d.poly(SECTION_A + SECTION_B, chamfer=CHAMFER_SIZE), BEAM_LENGTH)
s3d.pocket(beam, s3d.rect(CUTOUT_WIDTH, CUTOUT_HEIGHT), depth=CUTOUT_DEPTH + CHAMFER_SIZE, on=beam.face("top").move(x=FLANGE_WIDTH / 2 - CUTOUT_WIDTH / 2))
s3d.hole(beam, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).turn(rx=90).move(y=WEB_HEIGHT / 2, z=BEAM_LENGTH / 2))