import sand3d as s3d

DISC_DIAMETER = 80
HUB_DIAMETER = 30
COLLAR_THICKNESS = 10
DISC_THICKNESS = 8
RIB_WIDTH = 5
RIB_HEIGHT = 12
RIB_COUNT = 8
FILLET_RADIUS = 1

base = s3d.extrude("annular_base", s3d.circle(DISC_DIAMETER), DISC_THICKNESS)
s3d.hole(base, HUB_DIAMETER)
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_HEIGHT, RIB_WIDTH, r=FILLET_RADIUS), DISC_THICKNESS), z=DISC_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, HUB_DIAMETER / 2 + COLLAR_THICKNESS))
s3d.join(base, ribs)