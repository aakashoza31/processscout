import sand3d as s3d

OUTER_DIAMETER = 60.0
BODY_LENGTH = 30.0
BASE_THICKNESS = 8.0
CAVITY_DIAMETER = 30.0
POCKET_WIDTH = 20.0
POCKET_HEIGHT = 15.0
POCKET_DEPTH = 10.0
POCKET_FILLET = 1.0
COUNTERBORE_HOLE_DIA = 6.0
COUNTERBORE_DIA = 12.0
COUNTERBORE_DEPTH = 5.0

body = s3d.cylinder("body", OUTER_DIAMETER, BODY_LENGTH)
strip = s3d.box("profile_rectangle", OUTER_DIAMETER, BASE_THICKNESS, BODY_LENGTH)
s3d.join(body, strip)
s3d.hole(body, CAVITY_DIAMETER)

pocket_frame = s3d.Frame((OUTER_DIAMETER / 2 - POCKET_DEPTH, BODY_LENGTH / 2, BASE_THICKNESS + POCKET_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1))
pocket_tool = s3d.extrude("pocket_tool", s3d.rect(POCKET_WIDTH, POCKET_HEIGHT, r=POCKET_FILLET), POCKET_DEPTH + OUTER_DIAMETER, on=pocket_frame)
s3d.cut(body, pocket_tool)
