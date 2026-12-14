import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 6.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 5.0
CENTRAL_PIN_DIAMETER = 10.0
CENTRAL_PIN_HEIGHT = 4.0
MOUNT_HOLE_DIAMETER = 5.0
CHAMFER_SIZE = 0.5

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - RIB_WIDTH
plate = s3d.cylinder("Plate", 2 * inner_radius, PLATE_THICKNESS)
rim = s3d.tube("Raised rim", OUTER_DIAMETER, 2 * inner_radius, RIB_HEIGHT + 1)
rim = s3d.at(rim, z=PLATE_THICKNESS - 1)
s3d.join(plate, rim)
pin_straight = s3d.cylinder("Central pin", CENTRAL_PIN_DIAMETER, CENTRAL_PIN_HEIGHT - CHAMFER_SIZE)
pin_straight = s3d.at(pin_straight, z=PLATE_THICKNESS)
pin_bevel = s3d.cone("Pin top bevel", CENTRAL_PIN_DIAMETER, CHAMFER_SIZE, d2=CENTRAL_PIN_DIAMETER - 2 * CHAMFER_SIZE)
pin_bevel = s3d.at(pin_bevel, z=PLATE_THICKNESS + CENTRAL_PIN_HEIGHT - CHAMFER_SIZE)
s3d.join(plate, pin_straight, pin_bevel)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, outer_radius - RIB_WIDTH / 2))