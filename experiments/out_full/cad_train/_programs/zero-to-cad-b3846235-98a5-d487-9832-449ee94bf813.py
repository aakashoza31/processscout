import sand3d as s3d

WIDTH = 80.0
DEPTH = 15.0
BASE_THICK = 2.0
RIB_WIDTH = 30.0
RIB_DEPTH = 6.0
RIB_HEIGHT = 6.0
FILLET_RADIUS = 0.8
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
HOLE_OFFSET_Y = 0.0

base = s3d.extrude("Part", s3d.rect(WIDTH, DEPTH, r=FILLET_RADIUS), BASE_THICK)
rib = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_DEPTH, r=FILLET_RADIUS), RIB_HEIGHT), z=BASE_THICK)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING, 0).move(y=HOLE_OFFSET_Y))