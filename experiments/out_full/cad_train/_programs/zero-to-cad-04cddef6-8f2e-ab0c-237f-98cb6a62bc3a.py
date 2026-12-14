import sand3d as s3d

BASE_LENGTH = 90.0
BASE_WIDTH = 70.0
BASE_THICKNESS = 8.0
PAD_LENGTH = 60.0
PAD_WIDTH = 40.0
PAD_DEPTH = 2.0
CHAMFER_SIZE = 1.0
FIN_THICKNESS = 4.0
FIN_HEIGHT = 30.0
FIN_SPACING = 8.0
NUM_FINS = 5
MOUNT_HOLE_DIA = 2.5
MOUNT_HOLE_OFFSET_X = 20.0
MOUNT_HOLE_OFFSET_Y = 15.0

plate = s3d.at(s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS), z=11)
s3d.pocket(plate, s3d.rect(PAD_LENGTH, PAD_WIDTH), depth=PAD_DEPTH)
hole_frames = s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET_X, 2 * MOUNT_HOLE_OFFSET_Y, on=s3d.Frame((0, 0, 17)))
s3d.hole(plate, MOUNT_HOLE_DIA, on=hole_frames, depth=BASE_THICKNESS)
fins = s3d.at(s3d.box("Fin", BASE_LENGTH / 2, FIN_THICKNESS, FIN_HEIGHT), on=s3d.grid(1, NUM_FINS, 0, FIN_SPACING).move(y=-BASE_WIDTH / 2 + 3 * FIN_SPACING), x=BASE_LENGTH / 4)
s3d.join(plate, fins)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")