import sand3d as s3d

PLATE_WIDTH = 70.0
PLATE_HEIGHT = 50.0
PLATE_THICKNESS = 8.0
BEARING_DIAMETER = 30.0
PAD_WIDTH = 20.0
PAD_LENGTH = 20.0
PAD_HEIGHT = 4.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 6.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 2.0
RIB_SPACING = 15.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.hole(plate, BEARING_DIAMETER)
pad = s3d.at(s3d.box("Pad", PAD_WIDTH, PAD_LENGTH, PAD_HEIGHT), y=PLATE_HEIGHT / 2 - PAD_LENGTH / 2)
s3d.join(plate, pad)
slot_frames = s3d.grid(2, 1, PLATE_WIDTH - SLOT_WIDTH).turn(rz=0)
slots = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SLOT_LENGTH, PLATE_THICKNESS + 2 * PLATE_THICKNESS), on=slot_frames, z=-PLATE_THICKNESS)
s3d.cut(plate, slots)
holes = s3d.grid(2, 2, PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET, PLATE_HEIGHT - 2 * MOUNT_HOLE_OFFSET)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=holes)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, PLATE_WIDTH, RIB_HEIGHT), on=s3d.grid(1, 2, 0, 2 * RIB_SPACING).turn(rz=0), y=0)
s3d.join(plate, ribs)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top")