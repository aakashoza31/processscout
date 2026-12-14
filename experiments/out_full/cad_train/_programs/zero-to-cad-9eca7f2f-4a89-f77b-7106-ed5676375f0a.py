import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 20.0
WALL_THICKNESS = 4.0
PIN_BASE_RADIUS = 6.0
PIN_TIP_RADIUS = 3.0
PIN_LENGTH = 30.0
FILLET_RADIUS = 2.5
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING_X = 40.0
MOUNT_HOLE_SPACING_Y = 30.0
RIB_HEIGHT = 5.0
RIB_THICKNESS = 3.0
POCKET_DEPTH = 8.0
MATING_PLATE_THICKNESS = 2.0

pocket_length = BLOCK_LENGTH - 2 * WALL_THICKNESS
pocket_width = BLOCK_WIDTH - 2 * WALL_THICKNESS
pin_z = -BLOCK_HEIGHT / 2 + WALL_THICKNESS
base = s3d.extrude("Base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, chamfer=CHAMFER_DISTANCE), BLOCK_HEIGHT)
s3d.pocket(base, s3d.rect(pocket_length, pocket_width), depth=POCKET_DEPTH, on=base.face("bottom"))
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y))
pin = s3d.at(s3d.cone("Pin", PIN_BASE_RADIUS * 2, PIN_LENGTH, d2=PIN_TIP_RADIUS * 2), z=pin_z)
s3d.fillet(pin, FILLET_RADIUS, edges="top")
s3d.join(base, pin)
plate = s3d.extrude("MatingPlate", s3d.rect(pocket_length, pocket_width, r=FILLET_RADIUS), MATING_PLATE_THICKNESS)
plate = s3d.at(plate, z=BLOCK_HEIGHT)
s3d.join(base, plate)