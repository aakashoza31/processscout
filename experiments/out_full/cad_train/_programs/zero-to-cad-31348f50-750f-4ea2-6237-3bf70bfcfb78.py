import sand3d as s3d

BEAM_LENGTH = 100.0
FLANGE_WIDTH = 60.0
FLANGE_THICKNESS = 6.0
WEB_HEIGHT = 40.0
WEB_THICKNESS = 8.0
POCKET_MARGIN = 1.0
FILLET_RADIUS = 2.0

half_flange = FLANGE_WIDTH / 2
half_web = WEB_THICKNESS / 2
half_height = WEB_HEIGHT / 2
bottom_y = -(half_height + FLANGE_THICKNESS)
top_y = half_height + FLANGE_THICKNESS
profile = s3d.poly([
    (-half_flange, bottom_y),
    s3d.arc(center=(half_flange-FILLET_RADIUS, bottom_y+FILLET_RADIUS), r=FILLET_RADIUS, start=-90, end=0),
    (half_flange, -half_height),
    (half_web, -half_height),
    (half_web, half_height),
    (half_flange, half_height),
    s3d.arc(center=(half_flange-FILLET_RADIUS, top_y-FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90),
    (-half_flange, top_y),
    (-half_flange, half_height),
    (-half_web, half_height),
    (-half_web, -half_height),
    (-half_flange, -half_height),
])
beam = s3d.extrude("I-beam", profile, BEAM_LENGTH)
pocket_profile = s3d.poly([
    (0, -half_height + POCKET_MARGIN),
    (half_web-POCKET_MARGIN, -half_height+POCKET_MARGIN),
    (half_web-POCKET_MARGIN, -POCKET_MARGIN),
    (POCKET_MARGIN, -POCKET_MARGIN),
    (POCKET_MARGIN, POCKET_MARGIN),
    (half_web-POCKET_MARGIN, POCKET_MARGIN),
    (half_web-POCKET_MARGIN, half_height-POCKET_MARGIN),
    (0, half_height-POCKET_MARGIN),
])
cutter = s3d.extrude("Pocket cutter", pocket_profile, BEAM_LENGTH)
s3d.cut(beam, cutter)