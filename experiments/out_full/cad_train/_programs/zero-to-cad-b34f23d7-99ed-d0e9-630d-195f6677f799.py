import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
CORNER_FILLET = 3.0
BOTTOM_CHAMFER = 2.0
PIN_LENGTH = 6.0
PIN_WIDTH = 4.0
PIN_HEIGHT = 5.0
PIN_SPACING_X = 12.0
PIN_SPACING_Y = 12.0
NUM_PINS_X = 4
NUM_PINS_Y = 2
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 5.0

plate = s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.fillet(plate, CORNER_FILLET, edges="top")
s3d.chamfer(plate, BOTTOM_CHAMFER, edges="bottom")
hole_x = BLOCK_LENGTH / 2 - MOUNT_HOLE_OFFSET
hole_y = BLOCK_WIDTH / 2 - MOUNT_HOLE_OFFSET
s3d.hole(plate, MOUNT_HOLE_DIA, on=[(-hole_x, -hole_y), (-hole_x, hole_y), (hole_x, -hole_y), (hole_x, hole_y)])
pins = s3d.at(s3d.box("pin", PIN_LENGTH, PIN_WIDTH, PIN_HEIGHT), on=s3d.grid(NUM_PINS_X, NUM_PINS_Y, PIN_SPACING_X, PIN_SPACING_Y), z=BLOCK_HEIGHT)
s3d.join(plate, pins)