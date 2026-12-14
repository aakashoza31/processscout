import sand3d as s3d

OUTER_D = 60
RIM_INNER_D = 52
RIM_HEIGHT = 5
HUB_D = 20
HUB_HEIGHT = 3
POINTER_WIDTH = 3
POINTER_LENGTH = 23
POINTER_HEIGHT = 7.5

rim = s3d.extrude("rim", s3d.circle(OUTER_D), RIM_HEIGHT)
s3d.hole(rim, RIM_INNER_D)
hub = s3d.extrude("hub", s3d.circle(HUB_D), HUB_HEIGHT)
pointer = s3d.at(s3d.box("pointer", POINTER_LENGTH, POINTER_WIDTH, POINTER_HEIGHT), x=POINTER_LENGTH/2, z=0)
s3d.join(rim, hub, pointer)