import sand3d as s3d
SHANK_DIAMETER = 5.0
SHANK_LENGTH = 45.0
HEAD_DIAMETER = 12.0
HEAD_HEIGHT = 4.0
TRANSITION_FILLET = 1.0
HEAD_CHAMFER = 0.8
SLOT_WIDTH = 2.0
SLOT_HEIGHT = 4.0
SLOT_DEPTH = 2.0
shank = s3d.cylinder("Part", SHANK_DIAMETER, SHANK_LENGTH)
head = s3d.at(s3d.cylinder("Head", HEAD_DIAMETER, HEAD_HEIGHT), z=SHANK_LENGTH)
part = s3d.join(shank, head)
s3d.soften(part, TRANSITION_FILLET)
socket_profile = s3d.rect(SLOT_WIDTH, SLOT_HEIGHT, chamfer=HEAD_CHAMFER)
s3d.pocket(part, socket_profile, depth=SLOT_DEPTH, on=part.face("top"))