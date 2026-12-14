import sand3d as s3d
OUTER_WIDTH = 1092.2
OUTER_HEIGHT = 660.4
MIDDLE_WIDTH = 762.0
MIDDLE_HEIGHT = 381.0
OPENING_WIDTH = 736.6
OPENING_HEIGHT = 355.6
BASE_THICKNESS = 6.35
OUTER_THICKNESS = 12.7

base = s3d.extrude("lower_frame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), BASE_THICKNESS)
s3d.cut(base, s3d.at(s3d.box("opening_tool", OPENING_WIDTH, OPENING_HEIGHT, BASE_THICKNESS), z=0))
outer_riser = s3d.extrude("outer_riser", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), OUTER_THICKNESS - BASE_THICKNESS)
s3d.cut(outer_riser, s3d.at(s3d.box("middle_tool", MIDDLE_WIDTH, MIDDLE_HEIGHT, OUTER_THICKNESS - BASE_THICKNESS), z=0))
s3d.at(outer_riser, z=BASE_THICKNESS)
s3d.join(base, outer_riser)
inner_step = s3d.extrude("inner_frame", s3d.rect(MIDDLE_WIDTH, MIDDLE_HEIGHT), BASE_THICKNESS)
s3d.cut(inner_step, s3d.at(s3d.box("inner_opening_tool", OPENING_WIDTH, OPENING_HEIGHT, BASE_THICKNESS), z=0))
s3d.at(inner_step, z=0)
s3d.join(base, inner_step)