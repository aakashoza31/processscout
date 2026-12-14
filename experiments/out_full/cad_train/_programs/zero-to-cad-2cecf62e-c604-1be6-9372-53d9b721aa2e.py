import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 8.0
CHANNEL_WIDTH = 12.0
CHANNEL_DEPTH = 6.0
CLAMP_TAB_LENGTH = 15.0
CLAMP_TAB_THICKNESS = 5.0
BOLT_HOLE_DIAMETER = 3.0
BOLT_HOLE_COUNT = 2
SPLIT_SLOT_WIDTH = 6.0
SPLIT_SLOT_OVERLAP = 2.0

base = s3d.box("CableBracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
s3d.pocket(base, s3d.rect(CHANNEL_WIDTH, BRACKET_LENGTH), depth=CHANNEL_DEPTH, on=base.face("top"))
slot_length = BRACKET_LENGTH / 2 - SPLIT_SLOT_OVERLAP
hole_spacing = CLAMP_TAB_LENGTH / (BOLT_HOLE_COUNT + 1)
tab_x_offset = BRACKET_LENGTH / 2 - CLAMP_TAB_LENGTH / 2
s3d.hole(base, BOLT_HOLE_DIAMETER, on=(-tab_x_offset - CLAMP_TAB_LENGTH / 2 + hole_spacing, 0))
s3d.hole(base, BOLT_HOLE_DIAMETER, on=(-tab_x_offset - CLAMP_TAB_LENGTH / 2 + 2 * hole_spacing, 0))
s3d.hole(base, BOLT_HOLE_DIAMETER, on=(tab_x_offset - CLAMP_TAB_LENGTH / 2 + hole_spacing, 0))
s3d.hole(base, BOLT_HOLE_DIAMETER, on=(tab_x_offset - CLAMP_TAB_LENGTH / 2 + 2 * hole_spacing, 0))
slot = s3d.at(s3d.extrude("SplitSlot", s3d.rect(slot_length, SPLIT_SLOT_WIDTH), BRACKET_THICKNESS * 2), x=-BRACKET_LENGTH / 4, z=-BRACKET_THICKNESS / 2)
s3d.cut(base, slot)
