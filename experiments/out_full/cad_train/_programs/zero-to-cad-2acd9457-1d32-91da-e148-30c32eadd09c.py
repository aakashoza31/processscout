import sand3d as s3d

WIDTH = 70.0
DEPTH = 70.0
HEIGHT = 8.0
CORNER_RADIUS = 5.0
CENTRAL_HOLE_DIAMETER = 12.0
COUNTERBORE_DIAMETER = 20.0
COUNTERBORE_DEPTH = 2.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 4.0
SLOT_OFFSET = 30.0
SLOT_EDGE_CHAMFER = 0.5
RIB_WIDTH = 6.0
RIB_HEIGHT = 2.0
RIB_SPACING = 15.0

base = s3d.at(s3d.extrude("Result", s3d.rect(WIDTH, DEPTH, r=CORNER_RADIUS), HEIGHT), z=RIB_HEIGHT)
s3d.hole(base, CENTRAL_HOLE_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
slot = s3d.extrude("slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), HEIGHT + 2 * HEIGHT, both=True)
s3d.cut(base, s3d.at(slot, x=SLOT_OFFSET), s3d.at(s3d.copy(slot), x=-SLOT_OFFSET), s3d.at(s3d.copy(slot), y=SLOT_OFFSET, rz=90), s3d.at(s3d.copy(slot), y=-SLOT_OFFSET, rz=90))
s3d.chamfer(base, SLOT_EDGE_CHAMFER, angle=1)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), z=1)
s3d.join(base, s3d.at(rib, on=s3d.grid(3, 3, RIB_SPACING * 2, RIB_SPACING * 2)))