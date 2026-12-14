import sand3d as s3d

BEAM_LENGTH = 80.0
BEAM_HEIGHT = 60.0
FLANGE_WIDTH = 30.0
WEB_THICKNESS = 8.0
FLANGE_THICKNESS = 12.0
CHAMFER_DIST = 2.0

half_height = BEAM_HEIGHT / 2
half_flange = FLANGE_WIDTH / 2
half_web = WEB_THICKNESS / 2
inner_y = half_height - FLANGE_THICKNESS
profile = s3d.poly([
    (-half_flange, -half_height), (half_flange, -half_height),
    (half_flange, -inner_y), (half_web, -inner_y),
    (half_web, inner_y), (half_flange, inner_y),
    (half_flange, half_height), (-half_flange, half_height),
    (-half_flange, inner_y), (-half_web, inner_y),
    (-half_web, -inner_y), (-half_flange, -inner_y),
], chamfer=CHAMFER_DIST)
beam = s3d.extrude("beam", profile, BEAM_LENGTH)