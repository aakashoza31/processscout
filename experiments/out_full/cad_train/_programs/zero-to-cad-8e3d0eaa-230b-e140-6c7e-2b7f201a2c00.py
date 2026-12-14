import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 5.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 5.0
FILLET_RADIUS = 1.5

plate_profile = s3d.poly([(-BRACKET_LENGTH / 2, 0), (BRACKET_LENGTH / 2 - FILLET_RADIUS, 0), s3d.arc(center=(BRACKET_LENGTH / 2 - FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=-90, end=0), (BRACKET_LENGTH / 2, BRACKET_THICKNESS), (-BRACKET_LENGTH / 2, BRACKET_THICKNESS)])
bracket = s3d.extrude("bracket", plate_profile, BRACKET_WIDTH)
bracket = s3d.at(bracket, rx=90, y=BRACKET_WIDTH / 2)
bracket = s3d.pocket(bracket, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=BRACKET_THICKNESS, on=bracket.face("top"))