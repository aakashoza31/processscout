import sand3d as s3d

FRAME_WIDTH = 80
FRAME_HEIGHT = 60
FRAME_THICKNESS = 8
INNER_MARGIN = 10
RIB_WIDTH = 4
RIB_HEIGHT = 2
BOLT_HOLE_DIA = 5
HOLE_OFFSET = 5
CHAMFER_SIZE = 1
GUSSET_WIDTH = 5
GUSSET_HEIGHT = 15
SLOT_WIDTH = 4
SLOT_LENGTH = FRAME_WIDTH - 2 * RIB_WIDTH

INNER_WIDTH = FRAME_WIDTH - 2 * INNER_MARGIN
INNER_HEIGHT = FRAME_HEIGHT - 2 * INNER_MARGIN

base = s3d.extrude("base", s3d.rect(FRAME_WIDTH, FRAME_HEIGHT), FRAME_THICKNESS)
opening = s3d.at(s3d.box("opening", INNER_WIDTH, INNER_HEIGHT, FRAME_THICKNESS + 2), z=-1)
s3d.cut(base, opening)
rim = s3d.extrude("rim", s3d.rect(FRAME_WIDTH, FRAME_HEIGHT), RIB_HEIGHT)
rim_opening = s3d.at(s3d.box("rim opening", FRAME_WIDTH - 2 * RIB_WIDTH, FRAME_HEIGHT - 2 * RIB_WIDTH, RIB_HEIGHT + 2), z=-1)
s3d.cut(rim, rim_opening)
rim = s3d.at(rim, z=FRAME_THICKNESS)
s3d.join(base, rim)
s3d.chamfer(base, CHAMFER_SIZE)
posts = s3d.at(s3d.box("posts", GUSSET_WIDTH, GUSSET_WIDTH, GUSSET_HEIGHT), on=s3d.grid(2, 1, FRAME_WIDTH + GUSSET_WIDTH), x=0, z=0)
s3d.join(base, posts)
slots = s3d.at(s3d.box("slots", SLOT_LENGTH, FRAME_THICKNESS / 2, SLOT_WIDTH), on=s3d.grid(1, 2, 0, FRAME_HEIGHT - FRAME_THICKNESS / 2), z=FRAME_THICKNESS / 2)
s3d.cut(base, slots)