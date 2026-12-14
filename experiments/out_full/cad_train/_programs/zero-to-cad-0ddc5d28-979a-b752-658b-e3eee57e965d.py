import sand3d as s3d

LENGTH = 80.0
WIDTH = 30.0
THICKNESS = 10.0
EDGE_FILLET_RADIUS = 3.0
HOLE_DIAMETER = 5.0
HOLE_COUNT = 3
HOLE_MARGIN = 10.0
SLOT_WIDTH = 20.0
SLOT_HEIGHT = 6.0
SLOT_DEPTH = 6.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 4.0

base = s3d.extrude("base", s3d.rect(LENGTH, WIDTH, r=EDGE_FILLET_RADIUS), THICKNESS)
s3d.pocket(base, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=SLOT_DEPTH, on=base.face("top"))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, (LENGTH - 2 * HOLE_MARGIN) / (HOLE_COUNT - 1), 0))
left_rib = s3d.at(s3d.box("left rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), x=-(SLOT_WIDTH / 2 + RIB_WIDTH / 2), z=THICKNESS)
right_rib = s3d.at(s3d.box("right rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), x=SLOT_WIDTH / 2 + RIB_WIDTH / 2, z=THICKNESS)
s3d.join(base, left_rib, right_rib)
