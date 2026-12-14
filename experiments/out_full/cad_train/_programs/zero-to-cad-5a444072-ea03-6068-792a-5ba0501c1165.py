import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 5.0
TAB_LENGTH = 30.0
TAB_WIDTH = 20.0
SLOT_WIDTH = 8.0
SLOT_MARGIN = 10.0
CHAMFER_SIZE = 2.0

outline = s3d.poly([
    (-40, -30), (40, -30), (40, 10), (10, 10), (10, 30), (-40, 30),
], chamfer=CHAMFER_SIZE)
plate = s3d.extrude("Bracket", outline, BRACKET_THICKNESS)
slot_profile = s3d.rect(BRACKET_LENGTH - 2 * SLOT_MARGIN, SLOT_WIDTH, chamfer=CHAMFER_SIZE)
cutter = s3d.at(s3d.extrude("Slot cutter", slot_profile, 3 * BRACKET_THICKNESS), y=BRACKET_WIDTH / 2, z=-BRACKET_THICKNESS)
s3d.cut(plate, cutter)