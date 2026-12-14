import sand3d as s3d

OUTER_WIDTH = 508.0
OUTER_HEIGHT = 304.8
OPENING_WIDTH = 406.4
OPENING_HEIGHT = 254.0
RIM_OPENING_WIDTH = 355.6
RIM_OPENING_HEIGHT = 203.2
PLATE_DEPTH = 25.4
RIM_DEPTH = 6.35
OPENING_OFFSET = -25.4

plate = s3d.extrude("Frame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), PLATE_DEPTH)
opening = s3d.at(s3d.extrude("Main opening tool", s3d.rect(OPENING_WIDTH, OPENING_HEIGHT), PLATE_DEPTH), x=OPENING_OFFSET)
plate = s3d.cut(plate, opening)
rim = s3d.extrude("Raised rim", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), RIM_DEPTH)
rim_opening = s3d.at(s3d.extrude("Rim opening tool", s3d.rect(RIM_OPENING_WIDTH, RIM_OPENING_HEIGHT), RIM_DEPTH), x=OPENING_OFFSET)
rim = s3d.cut(rim, rim_opening)
rim = s3d.at(rim, z=PLATE_DEPTH)
s3d.join(plate, rim)