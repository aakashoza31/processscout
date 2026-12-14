import sand3d as s3d

OUTER_RADIUS = 40
SLOT_INNER_RADIUS = 10
SLOT_OUTER_RADIUS = 35
SLOT_WIDTH = 1
PLATE_THICKNESS = 2
SLOT_COUNT = 12

plate = s3d.cylinder("Slotted disk", OUTER_RADIUS * 2, PLATE_THICKNESS)
cutter = s3d.box("Radial slot", SLOT_OUTER_RADIUS - SLOT_INNER_RADIUS, SLOT_WIDTH, PLATE_THICKNESS * 2)
cutter = s3d.at(cutter, x=(SLOT_OUTER_RADIUS + SLOT_INNER_RADIUS) / 2, z=-PLATE_THICKNESS / 2)
s3d.cut(plate, s3d.at(cutter, on=s3d.ring(SLOT_COUNT, 0).turn()))