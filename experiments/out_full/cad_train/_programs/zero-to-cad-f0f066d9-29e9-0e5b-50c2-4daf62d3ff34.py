import sand3d as s3d

BODY_WIDTH = 80
BODY_DEPTH = 60
BODY_HEIGHT = 20
CAVITY_WIDTH = 60
CAVITY_DEPTH = 40
CAVITY_HEIGHT = 12
KEY_SLOT_WIDTH = 10
KEY_SLOT_DEPTH = 8
KEY_SLOT_HEIGHT = 10
KEY_SLOT_OFFSET_Y = 5
RIB_WIDTH = 4
RIB_DEPTH = 30
RIB_HEIGHT = 2
RIB_SPACING = 12
RIB_EMBED = 0.5
OUTER_CHAMFER = 1.0
STUD_DIAMETER = 5
STUD_HEIGHT = 8
STUD_HEAD_DIAMETER = 10
STUD_HEAD_HEIGHT = 3
STUD_EMBED = 0.5
STUD_Y_OFFSET = 5
STUD_COUNT = 4
STUD_ARRAY_SPACING = 18

body = s3d.box("Socket body", BODY_WIDTH, BODY_DEPTH, BODY_HEIGHT)
s3d.pocket(body, s3d.rect(CAVITY_WIDTH, CAVITY_DEPTH), depth=CAVITY_HEIGHT, on=body.face("top"))
s3d.chamfer(body, OUTER_CHAMFER, edges="top")

rib = s3d.box("Cavity rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT + RIB_EMBED)
ribs = s3d.at(rib, on=s3d.grid(3, 1, RIB_SPACING), z=BODY_HEIGHT - CAVITY_HEIGHT - RIB_EMBED)
s3d.join(body, ribs)

stud_y = BODY_DEPTH / 2 - STUD_Y_OFFSET
stud_base_z = BODY_HEIGHT - STUD_EMBED
stud_frames = s3d.grid(STUD_COUNT, 1, STUD_ARRAY_SPACING).move(y=stud_y, z=stud_base_z)
studs = s3d.at(s3d.cylinder("Stud", STUD_DIAMETER, STUD_HEIGHT), on=stud_frames)
heads = s3d.at(s3d.extrude("Stud head", s3d.polygon(6, STUD_HEAD_DIAMETER), STUD_HEAD_HEIGHT), on=stud_frames, z=STUD_HEIGHT)
s3d.join(body, studs, heads)