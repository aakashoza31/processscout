import sand3d as s3d

BODY_WIDTH = 10.5
BODY_DEPTH = 9.2
BODY_HEIGHT = 10.0
RIB_HEIGHT = 0.2
RIB_WIDTH = 0.08
RIB_PITCH = 0.22
RIB_COUNT_EACH_SIDE = 23
FIRST_RIB_START = 0.06

body = s3d.box("ribbed_block", BODY_WIDTH, BODY_DEPTH, BODY_HEIGHT)
ribs = s3d.extrude("rib", s3d.rect(RIB_WIDTH, BODY_DEPTH), RIB_HEIGHT)
positive = s3d.at(s3d.copy(ribs), z=BODY_HEIGHT, on=s3d.grid(RIB_COUNT_EACH_SIDE, px=RIB_PITCH).move(x=FIRST_RIB_START + RIB_WIDTH / 2 + (RIB_COUNT_EACH_SIDE - 1) * RIB_PITCH / 2))
negative = s3d.at(ribs, z=BODY_HEIGHT, on=s3d.grid(RIB_COUNT_EACH_SIDE, px=RIB_PITCH).move(x=-(FIRST_RIB_START + RIB_WIDTH / 2 + (RIB_COUNT_EACH_SIDE - 1) * RIB_PITCH / 2)))
s3d.join(body, positive, negative)