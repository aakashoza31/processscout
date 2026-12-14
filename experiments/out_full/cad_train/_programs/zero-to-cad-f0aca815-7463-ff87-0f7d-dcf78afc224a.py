import sand3d as s3d
LENGTH = 80.0
OVERALL_HEIGHT = 40.0
OVERALL_WIDTH = 30.0
WALL_THICKNESS = 4.0
FLANGE_THICKNESS = 6.0
VENT_SLOT_WIDTH = 30.0
VENT_SLOT_HEIGHT = 2.0
FILLET_RADIUS = 0.8
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 10.0
RIB_LENGTH = 20.0
RIB_HEIGHT = 6.0
RIB_THICKNESS = 2.0
part = s3d.box("channel", LENGTH, OVERALL_WIDTH, OVERALL_HEIGHT)
cavity = s3d.at(s3d.box("cavity", LENGTH + 0.02, OVERALL_WIDTH - WALL_THICKNESS, OVERALL_HEIGHT - 2 * FLANGE_THICKNESS), y=2.0, z=FLANGE_THICKNESS)
s3d.cut(part, cavity)
slot = s3d.at(s3d.box("vent", VENT_SLOT_WIDTH, WALL_THICKNESS + 0.01, VENT_SLOT_HEIGHT), y=-13.0, z=19.0)
s3d.cut(part, slot)
rib = s3d.at(s3d.box("rib", RIB_LENGTH, RIB_THICKNESS, RIB_HEIGHT), y=-16.0, z=17.0)
s3d.join(part, rib)
hole_frames = s3d.grid(2, 2, LENGTH - 2 * MOUNT_HOLE_OFFSET, OVERALL_HEIGHT - FLANGE_THICKNESS).move(y=15.0, z=5.0)
s3d.hole(part, MOUNT_HOLE_DIA, on=hole_frames)
s3d.soften(part, FILLET_RADIUS)
s3d.transform(part, y=1.0)