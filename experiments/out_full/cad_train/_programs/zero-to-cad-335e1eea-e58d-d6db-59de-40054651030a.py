import sand3d as s3d

BEAM_LENGTH = 80.0
BEAM_HEIGHT = 40.0
FLANGE_WIDTH = 30.0
FLANGE_THICKNESS = 4.0
WEB_THICKNESS = 4.0
POCKET_DIAMETER = 5.0
POCKET_DEPTH = 3.0
POCKET_ROWS = 3
POCKET_SPACING_Y = 22.0

half_w = FLANGE_WIDTH / 2
half_web = WEB_THICKNESS / 2
cross_section = s3d.poly([
    (-half_w, 0), (half_w, 0),
    (half_w, FLANGE_THICKNESS), (half_web, FLANGE_THICKNESS),
    (half_web, BEAM_HEIGHT - FLANGE_THICKNESS),
    (half_w, BEAM_HEIGHT - FLANGE_THICKNESS),
    (half_w, BEAM_HEIGHT), (-half_w, BEAM_HEIGHT),
    (-half_w, BEAM_HEIGHT - FLANGE_THICKNESS),
    (-half_web, BEAM_HEIGHT - FLANGE_THICKNESS),
    (-half_web, FLANGE_THICKNESS), (-half_w, FLANGE_THICKNESS)
])
beam = s3d.extrude("Beam", cross_section, BEAM_LENGTH)
beam = s3d.transform(beam, rx=90, y=BEAM_LENGTH / 2)
top = s3d.Frame((0, 0, BEAM_HEIGHT))
s3d.pocket(beam, s3d.circle(POCKET_DIAMETER), depth=POCKET_DEPTH,
           on=s3d.grid(2, POCKET_ROWS, FLANGE_WIDTH / 2, POCKET_SPACING_Y, on=top).move(y=BEAM_LENGTH / 2 - 2 * POCKET_SPACING_Y))