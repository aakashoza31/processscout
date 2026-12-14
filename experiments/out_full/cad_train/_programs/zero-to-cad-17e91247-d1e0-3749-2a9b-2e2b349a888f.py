import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 10.0
VENT_DIAMETER = 20.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0
CHAMFER_SIZE = 0.5
SLOT_WIDTH = 5.0
SLOT_LENGTH = 30.0

profile = s3d.poly([(-PLATE_LENGTH / 2, -PLATE_WIDTH / 2), (PLATE_LENGTH / 2, -PLATE_WIDTH / 2), s3d.spline([(PLATE_LENGTH / 2, PLATE_WIDTH / 2), (PLATE_LENGTH * 0.25, PLATE_WIDTH / 2 - 5), (0, PLATE_WIDTH / 2 - 10), (-PLATE_LENGTH * 0.25, PLATE_WIDTH / 2 - 5), (-PLATE_LENGTH / 2, PLATE_WIDTH / 2 - 10)])])
plate = s3d.extrude("plate", profile, PLATE_THICKNESS)
s3d.hole(plate, VENT_DIAMETER, on=(0, 0))
mount_frames = [s3d.Frame((x, 0, PLATE_THICKNESS / 2), normal=(0, 1, 0)) for x in (-PLATE_LENGTH / 2 + MOUNT_HOLE_OFFSET, PLATE_LENGTH / 2 - MOUNT_HOLE_OFFSET)]
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=mount_frames)
slot_tool = s3d.at(s3d.box("slot_tool", PLATE_THICKNESS * 2, SLOT_WIDTH, SLOT_LENGTH), x=PLATE_LENGTH / 2 - PLATE_THICKNESS, y=0, z=-PLATE_THICKNESS / 2)
s3d.cut(plate, slot_tool)
s3d.chamfer(plate, CHAMFER_SIZE, angle=30)