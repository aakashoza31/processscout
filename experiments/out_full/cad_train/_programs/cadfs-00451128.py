import sand3d as s3d

OVERALL_WIDTH = 60.0
PROFILE_LENGTH = 1724.0
CORNER_HOLE_OFFSET = 25.0
CORNER_HOLE_DIAMETER = 6.0
INNER_HOLE_OFFSET = 15.0
INNER_HOLE_DIAMETER = 5.0
OUTER_CORNER_RADIUS = 2.0
SLOT_OPENING_WIDTH = 6.3
SLOT_CAVITY_WIDTH = 10.3
SLOT_OPENING_DEPTH = 2.5
SLOT_CAVITY_DEPTH = 5.0

body = s3d.extrude("profile", s3d.rect(OVERALL_WIDTH, OVERALL_WIDTH, r=OUTER_CORNER_RADIUS), PROFILE_LENGTH)
s3d.hole(body, CORNER_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * CORNER_HOLE_OFFSET, 2 * CORNER_HOLE_OFFSET))
s3d.hole(body, INNER_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * INNER_HOLE_OFFSET, 2 * INNER_HOLE_OFFSET))

opening = s3d.at(s3d.box("slot opening", SLOT_OPENING_WIDTH, SLOT_OPENING_DEPTH, PROFILE_LENGTH + 20.0), y=OVERALL_WIDTH / 2 - SLOT_OPENING_DEPTH / 2)
cavity = s3d.at(s3d.box("slot cavity", SLOT_CAVITY_WIDTH, SLOT_CAVITY_DEPTH, PROFILE_LENGTH + 20.0), y=OVERALL_WIDTH / 2 - SLOT_OPENING_DEPTH - SLOT_CAVITY_DEPTH / 2)
opening_side = s3d.at(s3d.box("side slot opening", SLOT_OPENING_DEPTH, SLOT_OPENING_WIDTH, PROFILE_LENGTH + 20.0), x=OVERALL_WIDTH / 2 - SLOT_OPENING_DEPTH / 2)
cavity_side = s3d.at(s3d.box("side slot cavity", SLOT_CAVITY_DEPTH, SLOT_CAVITY_WIDTH, PROFILE_LENGTH + 20.0), x=OVERALL_WIDTH / 2 - SLOT_OPENING_DEPTH - SLOT_CAVITY_DEPTH / 2)
tools = [opening, cavity, opening_side, cavity_side,
         s3d.transform(s3d.copy(opening), mirror="y"), s3d.transform(s3d.copy(cavity), mirror="y"),
         s3d.transform(s3d.copy(opening_side), mirror="x"), s3d.transform(s3d.copy(cavity_side), mirror="x")]
s3d.cut(body, tools)