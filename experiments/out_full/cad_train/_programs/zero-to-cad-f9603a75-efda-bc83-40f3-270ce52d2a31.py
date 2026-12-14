import sand3d as s3d
OUTER_RADIUS = 45.0
PLATE_THICKNESS = 5.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 2.0
FILLET_RADIUS = 0.6
SLOT_WIDTH = 4.0
SLOT_LENGTH = 15.0
SLOT_DEPTH = 3.0
SLOT_COUNT = 4
RIB_THICKNESS = 1.5
RIB_WIDTH = 8.0
RIB_LENGTH = 20.0
plate = s3d.cylinder("Plate", 2 * OUTER_RADIUS, PLATE_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="top bottom")
groove = s3d.cylinder("Groove", 2 * OUTER_RADIUS, GROOVE_DEPTH)
inner = s3d.cylinder("Groove core", 2 * (OUTER_RADIUS-GROOVE_WIDTH), GROOVE_DEPTH+2)
s3d.cut(groove, s3d.at(inner, z=-1))
s3d.cut(plate, s3d.at(groove, z=PLATE_THICKNESS-GROOVE_DEPTH))
slot = s3d.extrude("Slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), SLOT_DEPTH)
s3d.cut(plate, s3d.at(slot, on=s3d.ring(SLOT_COUNT, OUTER_RADIUS-SLOT_WIDTH/2), z=PLATE_THICKNESS-SLOT_DEPTH))
rib = s3d.extrude("Rib", s3d.rect(RIB_LENGTH, RIB_WIDTH), RIB_THICKNESS)
s3d.join(plate, s3d.at(rib, on=s3d.ring(4, OUTER_RADIUS-GROOVE_WIDTH-RIB_THICKNESS/2)))