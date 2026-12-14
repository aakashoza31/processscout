import sand3d as s3d

SHROUD_LENGTH = 30.0
SHROUD_WIDTH = 70.0
SHROUD_HEIGHT = 50.0
WALL_THICKNESS = 10.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 20.0
SLOT_SPACING = 15.0
FILLET_RADIUS = 1.5
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIAMETER = 8.0
MOUNT_HOLE_OFFSET = 20.0
RIB_HEIGHT = SHROUD_HEIGHT - WALL_THICKNESS
RIB_WIDTH = WALL_THICKNESS / 2.0
RIB_THICKNESS = WALL_THICKNESS / 2.0

profile = s3d.extrude("vertical bar", s3d.rect(WALL_THICKNESS, SHROUD_HEIGHT), SHROUD_LENGTH)
bar = s3d.extrude("horizontal bar", s3d.rect(SHROUD_WIDTH, WALL_THICKNESS), SHROUD_LENGTH)
s3d.join(profile, bar)
s3d.chamfer(profile, CHAMFER_DISTANCE)
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH, r=FILLET_RADIUS), WALL_THICKNESS + 2 * CHAMFER_DISTANCE, both=True)
slot = s3d.at(slot, ry=90, z=SHROUD_LENGTH - SLOT_SPACING / 3)
s3d.cut(profile, slot)
s3d.hole(profile, MOUNT_HOLE_DIAMETER, on=(MOUNT_HOLE_OFFSET, WALL_THICKNESS / 2))
rib = s3d.box("reinforcement rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT)
rib = s3d.at(rib, x=SHROUD_WIDTH / 2 + RIB_THICKNESS / 2, z=(SHROUD_LENGTH - RIB_HEIGHT) / 2)
s3d.join(profile, rib)
profile = s3d.transform(profile, x=-2.5, z=5)