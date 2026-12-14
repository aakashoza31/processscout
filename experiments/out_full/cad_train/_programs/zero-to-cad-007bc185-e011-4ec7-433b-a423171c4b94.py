import sand3d as s3d

KNURL_CYL_DIA = 40
KNURL_LENGTH = 60
SHANK_DIA = 30
SHANK_LENGTH = 30
FILLET_RADIUS = 3
TRANSITION_HEIGHT = FILLET_RADIUS * 2
MOUNT_HOLE_DIA = 8
COUNTERBORE_DIA = 14
COUNTERBORE_DEPTH = 4
MOUNT_HOLE_DEPTH = KNURL_LENGTH + SHANK_LENGTH
KNURL_WIDTH = 2
KNURL_DEPTH = 1.5
KNURL_PITCH = 8
KNURL_COUNT = int(KNURL_LENGTH / KNURL_PITCH)

body = s3d.cylinder("body", KNURL_CYL_DIA, KNURL_LENGTH)
transition_tool = s3d.cone("transition tool", KNURL_CYL_DIA, KNURL_LENGTH - TRANSITION_HEIGHT, d2=SHANK_DIA)
body = s3d.cut(body, transition_tool)
shank = s3d.at(s3d.cylinder("shank", SHANK_DIA, SHANK_LENGTH), z=KNURL_LENGTH)
body = s3d.join(body, shank)
knurl_tool = s3d.cylinder("knurl tool", KNURL_WIDTH, KNURL_DEPTH)
body = s3d.cut(body, s3d.at(knurl_tool, on=s3d.ring(KNURL_COUNT, KNURL_CYL_DIA / 2 - KNURL_DEPTH / 2)))
s3d.hole(body, MOUNT_HOLE_DIA, depth=MOUNT_HOLE_DEPTH, cbore=(COUNTERBORE_DIA, COUNTERBORE_DEPTH))