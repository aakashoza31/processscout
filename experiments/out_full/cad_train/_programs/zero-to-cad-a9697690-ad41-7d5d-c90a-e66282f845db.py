import sand3d as s3d

COVER_DIAMETER = 80
COVER_THICKNESS = 5
SLOT_COUNT = 8
SLOT_WIDTH = 5
SLOT_LENGTH = 30
SLOT_CLEARANCE = 5
RIB_HEIGHT = 2
RIB_WIDTH = 20
RIB_LENGTH = 60
FILLET_RADIUS = 2
R_SLOT_CENTER = COVER_DIAMETER / 2 - SLOT_LENGTH / 2 - SLOT_CLEARANCE

cover = s3d.cylinder("Cover", COVER_DIAMETER, COVER_THICKNESS)
slots = s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH, r=FILLET_RADIUS), COVER_THICKNESS * 1.2)
slots = s3d.at(slots, z=-COVER_THICKNESS * 0.1)
s3d.cut(cover, s3d.at(slots, on=s3d.ring(SLOT_COUNT, R_SLOT_CENTER)))
rib = s3d.extrude("Bottom rib", s3d.rect(RIB_WIDTH, RIB_LENGTH, r=FILLET_RADIUS), RIB_HEIGHT)
rib = s3d.at(rib, z=-RIB_HEIGHT)
s3d.join(cover, rib)