import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 8.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_SPACING = 10.0
CLEARANCE_HOLE_DIAMETER = 6.0
CLEARANCE_HOLE_DEPTH = BASE_THICKNESS + 2.0
CLEARANCE_HOLE_CHAMFER = 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 15.0
MOUNT_HOLE_CHAMFER = 0.5

plate = s3d.extrude("Plate", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS)
s3d.hole(plate, CLEARANCE_HOLE_DIAMETER)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, BASE_LENGTH - 2 * MOUNT_HOLE_OFFSET))
s3d.chamfer(plate, CLEARANCE_HOLE_CHAMFER, edges="side", angle=45)

rib_pitch = RIB_WIDTH + RIB_SPACING
rib_count = int((BASE_LENGTH - 2 * RIB_SPACING) // rib_pitch)
rib_x = -BASE_LENGTH / 2 + RIB_SPACING + RIB_WIDTH / 2
rib_frames = [s3d.Frame((rib_x, 0, 0)), s3d.Frame((rib_x + rib_pitch, 0, 0)), s3d.Frame((rib_x + 2 * rib_pitch, 0, 0))]
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), on=rib_frames, z=BASE_THICKNESS)
s3d.join(plate, ribs)
