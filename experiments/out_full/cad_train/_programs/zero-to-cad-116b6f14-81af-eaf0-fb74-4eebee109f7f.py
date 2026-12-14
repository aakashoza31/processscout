import sand3d as s3d

PLATE_RADIUS = 40.0
PLATE_THICKNESS = 10.0
APERTURE_RADIUS = 10.0
FILLET_RADIUS = 3.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0
SLOT_OFFSET_FROM_EDGE = 5.0

plate = s3d.revolve("BasePlate", [
    (APERTURE_RADIUS, 0),
    (PLATE_RADIUS, 0),
    (PLATE_RADIUS, PLATE_THICKNESS - FILLET_RADIUS),
    s3d.arc(center=(PLATE_RADIUS - FILLET_RADIUS, PLATE_THICKNESS - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90),
    (APERTURE_RADIUS + FILLET_RADIUS, PLATE_THICKNESS),
    s3d.arc(center=(APERTURE_RADIUS + FILLET_RADIUS, PLATE_THICKNESS - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=180),
])
slot_center_x = PLATE_RADIUS - SLOT_OFFSET_FROM_EDGE - SLOT_WIDTH / 2
slot = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_LENGTH, PLATE_THICKNESS + 2), x=slot_center_x, z=PLATE_THICKNESS / 2)
other_slot = s3d.transform(s3d.copy(slot), mirror="x")
s3d.cut(plate, slot, other_slot)