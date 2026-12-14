import sand3d as s3d

OUTER_DIAMETER = 80
THROUGH_HOLE_DIAMETER = 40
COUPLER_LENGTH = 60
GROOVE_RADIAL_WIDTH = 8
GROOVE_DEPTH = 6
CHAMFER_DISTANCE = 2.0
MOUNT_HOLE_DIAMETER = 6
MOUNT_SPACING = 30
HOLE_X_OFFSET = 35
SLOT_WIDTH = 12
SLOT_HEIGHT = 6
SLOT_DEPTH = 4
COUNTERBORE_DIAMETER = 12
COUNTERBORE_DEPTH = 5
CUTTER_EXTRA = 2

part = s3d.cylinder("Coupler", OUTER_DIAMETER, COUPLER_LENGTH)
s3d.hole(part, THROUGH_HOLE_DIAMETER)
groove_outer = s3d.cylinder("Groove outer cutter", OUTER_DIAMETER, GROOVE_DEPTH)
groove_inner = s3d.cylinder("Groove inner cutter", OUTER_DIAMETER - 2 * GROOVE_RADIAL_WIDTH, GROOVE_DEPTH)
groove_outer = s3d.at(groove_outer, z=(COUPLER_LENGTH - GROOVE_DEPTH) / 2)
groove_inner = s3d.at(groove_inner, z=(COUPLER_LENGTH - GROOVE_DEPTH) / 2 - 0.005)
s3d.cut(groove_outer, groove_inner)
s3d.cut(part, groove_outer)
radial = s3d.cylinder("Mount holes", MOUNT_HOLE_DIAMETER, 2 * OUTER_DIAMETER)
radial = s3d.at(radial, ry=90, z=MOUNT_SPACING / 2)
radial2 = s3d.cylinder("Mount holes opposite", MOUNT_HOLE_DIAMETER, 2 * OUTER_DIAMETER)
radial2 = s3d.at(radial2, ry=90, z=-MOUNT_SPACING / 2)
s3d.cut(part, radial, radial2)
cb = s3d.cylinder("Counterbore cutter", COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH + CUTTER_EXTRA)
cb = s3d.at(cb, ry=90, x=OUTER_DIAMETER / 2 - COUNTERBORE_DEPTH / 2 + CUTTER_EXTRA / 2, z=COUPLER_LENGTH / 2)
s3d.cut(part, cb)