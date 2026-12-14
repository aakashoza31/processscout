import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_THICKNESS = 5.0
PIN_DIAMETER = 8.0
PIN_HEIGHT = 20.0
NUM_PINS = 6
EDGE_MARGIN = 10.0
MOUNT_PLATE_THICKNESS = 8.0
MOUNT_PLATE_EXTENSION = 20.0
POCKET_WIDTH = 30.0
POCKET_LENGTH = 40.0
POCKET_DEPTH = 3.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 25.0
MOUNT_HOLE_ROWS = 2
CHAMFER_SIZE = 0.8

available_width = BASE_WIDTH - 2 * EDGE_MARGIN
pin_spacing = (available_width - NUM_PINS * PIN_DIAMETER) / (NUM_PINS - 1)
pin_pitch = PIN_DIAMETER + pin_spacing
mount_plate_y = BASE_DEPTH / 2
mount_plate_height = BASE_THICKNESS + MOUNT_PLATE_THICKNESS
base = s3d.at(s3d.box("Part", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS), y=-MOUNT_PLATE_EXTENSION/2, z=MOUNT_PLATE_THICKNESS/2)
plate = s3d.at(s3d.box("MountPlate", BASE_WIDTH, MOUNT_PLATE_EXTENSION, mount_plate_height), y=mount_plate_y, z=0)
s3d.join(base, plate)
pins = s3d.at(s3d.cylinder("Pin", PIN_DIAMETER, PIN_HEIGHT), on=s3d.grid(NUM_PINS, 1, pin_pitch).move(y=-MOUNT_PLATE_EXTENSION/2), z=BASE_THICKNESS + MOUNT_PLATE_THICKNESS/2)
s3d.join(base, pins)
s3d.hole(base, MOUNT_HOLE_DIA, depth=mount_plate_height + BASE_THICKNESS + mount_plate_height + BASE_THICKNESS + PIN_HEIGHT, on=s3d.grid(3, 1, MOUNT_HOLE_SPACING).move(x=-MOUNT_HOLE_SPACING/10, y=BASE_DEPTH/2 - MOUNT_HOLE_SPACING/2, z=mount_plate_height))
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH, on=base.face("top").move(y=BASE_DEPTH/2))
s3d.chamfer(base, CHAMFER_SIZE, edges="side", angle=45)