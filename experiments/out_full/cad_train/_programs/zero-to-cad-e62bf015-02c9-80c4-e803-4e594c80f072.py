import sand3d as s3d

RIB_WIDTH = 4
RIB_HEIGHT = 3
RIB_DEPTH = 2

rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_DEPTH)
circle = s3d.extrude("circle", s3d.circle(RIB_WIDTH), RIB_DEPTH)
s3d.join(rib, circle)