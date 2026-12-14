import sand3d as s3d

OVERALL_SIZE = 80
THICKNESS = 5
ARM_LENGTH = 30
ARM_WIDTH = 15
CENTRAL_CUTOUT = ARM_WIDTH - 4
FLANGE_HEIGHT = 8
FLANGE_THICKNESS = 2
HOLE_DIAMETER = 4
HOLE_SPACING_X = 10
HOLE_SPACING_Y = 12
HOLE_ROWS = 2
HOLE_COLS = 3
CHAMFER_SIZE = 0.5

ARM_SPAN = CENTRAL_CUTOUT + 2 * ARM_LENGTH
CUTTER_EXTRA_DEPTH = THICKNESS + 2 * FLANGE_HEIGHT
FLANGE_OFFSET = ARM_SPAN / 2 + FLANGE_THICKNESS / 2
BASE_Z = FLANGE_HEIGHT / 2 - THICKNESS / 2

base = s3d.extrude("cross base", s3d.rect(ARM_WIDTH, ARM_SPAN), THICKNESS)
base = s3d.at(base, z=BASE_Z)
other_arm = s3d.extrude("cross arm", s3d.rect(ARM_SPAN, ARM_WIDTH), THICKNESS)
other_arm = s3d.at(other_arm, z=BASE_Z)
s3d.join(base, other_arm)
s3d.pocket(base, s3d.rect(CENTRAL_CUTOUT, CENTRAL_CUTOUT), depth=CUTTER_EXTRA_DEPTH)

flange_north = s3d.box("north flange", ARM_WIDTH, FLANGE_THICKNESS, FLANGE_HEIGHT)
flange_south = s3d.box("south flange", ARM_WIDTH, FLANGE_THICKNESS, FLANGE_HEIGHT)
flange_east = s3d.box("east flange", FLANGE_THICKNESS, ARM_WIDTH, FLANGE_HEIGHT)
flange_west = s3d.box("west flange", FLANGE_THICKNESS, ARM_WIDTH, FLANGE_HEIGHT)
s3d.chamfer(flange_north, CHAMFER_SIZE)
s3d.chamfer(flange_south, CHAMFER_SIZE)
s3d.chamfer(flange_east, CHAMFER_SIZE)
s3d.chamfer(flange_west, CHAMFER_SIZE)
s3d.at(flange_north, x=0, y=FLANGE_OFFSET, z=0)
s3d.at(flange_south, x=0, y=-FLANGE_OFFSET, z=0)
s3d.at(flange_east, x=FLANGE_OFFSET, y=0, z=0)
s3d.at(flange_west, x=-FLANGE_OFFSET, y=0, z=0)
s3d.join(base, flange_north, flange_south, flange_east, flange_west)

north_cy = CENTRAL_CUTOUT / 2 + ARM_LENGTH / 2
south_cy = -north_cy
east_cx = north_cy
west_cx = -north_cy
hole_frames = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y, on=s3d.Frame((0, north_cy, THICKNESS + BASE_Z)))
hole_frames += s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y, on=s3d.Frame((0, south_cy, THICKNESS + BASE_Z)))
hole_frames += s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y, on=s3d.Frame((east_cx, 0, THICKNESS + BASE_Z)))
hole_frames += s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y, on=s3d.Frame((west_cx, 0, THICKNESS + BASE_Z)))
s3d.hole(base, HOLE_DIAMETER, on=hole_frames)
