import sand3d as s3d
OUTER_DIAMETER = 92.0
PLATE_THICKNESS = 10.0
CENTRAL_HOLE_DIAMETER = 20.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_RADIUS = 30.0
MOUNT_COUNT = 4
SLOT_WIDTH = 6.0
SLOT_LENGTH = 20.0
MID_RIB_THICKNESS = 2.0
MID_RIB_WIDTH = 8.0
inner_rib_diameter = OUTER_DIAMETER - 2 * RIB_WIDTH
total_height = PLATE_THICKNESS + RIB_HEIGHT
base = s3d.extrude("plate", s3d.polygon(6, OUTER_DIAMETER), PLATE_THICKNESS)
rib = s3d.at(s3d.extrude("raised hex rib", s3d.polygon(6, inner_rib_diameter), RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, rib)
mid_rib = s3d.at(s3d.box("mid rib", MID_RIB_WIDTH, OUTER_DIAMETER - 2 * RIB_WIDTH, MID_RIB_THICKNESS), z=total_height - MID_RIB_THICKNESS / 2)
s3d.join(base, mid_rib)
s3d.hole(base, CENTRAL_HOLE_DIAMETER)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_COUNT, MOUNT_RADIUS))
slot = s3d.at(s3d.box("slot tool", SLOT_LENGTH, SLOT_WIDTH, total_height + 2 * CHAMFER_SIZE), x=OUTER_DIAMETER / 2 - SLOT_LENGTH / 2, z=-CHAMFER_SIZE)
s3d.cut(base, slot)
s3d.chamfer(base, CHAMFER_SIZE)