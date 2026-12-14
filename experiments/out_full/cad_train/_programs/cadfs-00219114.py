import sand3d as s3d

PART_WIDTH = 200.0
PART_HEIGHT = 35.0
EXTRUSION_DEPTH = 350.0
NOTCH_RISE = 3.5
NOTCH_EXTRA = 3.0
NOTCH_TOOL_HEIGHT = NOTCH_RISE + NOTCH_EXTRA

part = s3d.extrude("ParametricPart", s3d.rect(PART_WIDTH, PART_HEIGHT), EXTRUSION_DEPTH)
notch_25 = s3d.extrude("notch_25", s3d.rect(25.0, NOTCH_TOOL_HEIGHT), EXTRUSION_DEPTH)
notch_40 = s3d.extrude("notch_40", s3d.rect(40.0, NOTCH_TOOL_HEIGHT), EXTRUSION_DEPTH)
notch_60 = s3d.extrude("notch_60", s3d.rect(60.0, NOTCH_TOOL_HEIGHT), EXTRUSION_DEPTH)
notch_25 = s3d.at(notch_25, x=-67.5, y=-PART_HEIGHT / 2 - NOTCH_EXTRA / 2 + NOTCH_RISE / 2)
notch_40 = s3d.at(notch_40, x=-15.0, y=-PART_HEIGHT / 2 - NOTCH_EXTRA / 2 + NOTCH_RISE / 2)
notch_60 = s3d.at(notch_60, x=60.0, y=-PART_HEIGHT / 2 - NOTCH_EXTRA / 2 + NOTCH_RISE / 2)
s3d.cut(part, notch_25, notch_40, notch_60)