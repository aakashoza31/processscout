import sand3d as s3d

FRAME_LENGTH = 80.0
FRAME_WIDTH = 50.0
FRAME_HEIGHT = 30.0
WALL_THICKNESS = 6.0
INTERNAL_FILLET = 5.0
MOUNT_HOLE_DIAMETER = 8.0
MOUNT_HOLE_OFFSET = 10.0
RIB_THICKNESS = 4.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 20.0
VENT_SLOT_WIDTH = 30.0
VENT_SLOT_HEIGHT = 6.0
VENT_SLOT_SPACING = 15.0
VENT_SLOT_COUNT = 2

outer = s3d.extrude("frame", s3d.rect(FRAME_LENGTH, FRAME_WIDTH, r=INTERNAL_FILLET), FRAME_HEIGHT)
cavity = s3d.at(s3d.extrude("cavity", s3d.rect(FRAME_LENGTH - 2 * WALL_THICKNESS, FRAME_WIDTH - 2 * WALL_THICKNESS, r=INTERNAL_FILLET), FRAME_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, cavity)
mount_frames = s3d.grid(2, 2, FRAME_LENGTH - 2 * MOUNT_HOLE_OFFSET, FRAME_WIDTH - 2 * MOUNT_HOLE_OFFSET)
s3d.hole(outer, MOUNT_HOLE_DIAMETER, on=mount_frames)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=FRAME_LENGTH / 2 + RIB_WIDTH / 2, z=(FRAME_HEIGHT - RIB_HEIGHT) / 2)
rib_other = s3d.transform(s3d.copy(rib), mirror="x")
s3d.join(outer, rib, rib_other)
slots = s3d.at(s3d.box("vent cutter", VENT_SLOT_WIDTH, WALL_THICKNESS, VENT_SLOT_HEIGHT), y=FRAME_WIDTH / 2 - WALL_THICKNESS / 2, z=(FRAME_HEIGHT - VENT_SLOT_SPACING) / 2 - VENT_SLOT_HEIGHT / 2)
slot_pair = s3d.at(s3d.copy(slots), z=VENT_SLOT_SPACING)
s3d.cut(outer, slots, slot_pair)