import sand3d as s3d

OUTER_RADIUS = 30
JAW_LENGTH = 80
INNER_RADIUS_BASE = 15
INNER_RADIUS_TIP = 10
FILLET_RADIUS = 2
M5_HOLE_DIAMETER = 5.5
COUNTERBORE_DIAMETER = 10
COUNTERBORE_DEPTH = 10
MOUNT_HOLE_DIAMETER = 6.5
MOUNT_OFFSET_Z = 20
MOUNT_OFFSET_Z2 = 60
SLOT_WIDTH = 12
SLOT_HEIGHT = 4
SLOT_DEPTH = 6

jaw = s3d.cylinder("jaw", OUTER_RADIUS * 2, JAW_LENGTH)
inner = s3d.cone("tapered inner cutter", INNER_RADIUS_TIP * 2, JAW_LENGTH, d2=INNER_RADIUS_BASE * 2)
s3d.cut(jaw, inner)
s3d.fillet(jaw, FILLET_RADIUS, edges="all")
radial = s3d.cylinder("radial mounting holes", MOUNT_HOLE_DIAMETER, OUTER_RADIUS * 2 + FILLET_RADIUS)
radial = s3d.at(radial, x=-(OUTER_RADIUS * 2 + FILLET_RADIUS) / 2, z=MOUNT_OFFSET_Z, ry=90)
radial2 = s3d.at(s3d.copy(radial), z=MOUNT_OFFSET_Z2)
s3d.cut(jaw, radial, radial2)
slot = s3d.box("radial rectangular slot", SLOT_DEPTH + FILLET_RADIUS, SLOT_WIDTH, SLOT_HEIGHT)
slot = s3d.at(slot, x=OUTER_RADIUS - SLOT_DEPTH / 2 + FILLET_RADIUS / 2, z=JAW_LENGTH / 2 - SLOT_HEIGHT / 2)
s3d.cut(jaw, slot)