import sand3d as s3d

PLATE_THICKNESS = 5.0
PLATE_HEIGHT = 45.0
PLATE_LENGTH = 120.0
CHAMFER_WIDTH = 5.0
PIN_RADIUS = 0.8
PIN_LENGTH = 2.5

plate = s3d.extrude("Chamfered_plate", s3d.poly([(-PLATE_THICKNESS / 2 + CHAMFER_WIDTH, PLATE_HEIGHT / 2), (PLATE_THICKNESS / 2, PLATE_HEIGHT / 2), (PLATE_THICKNESS / 2, -PLATE_HEIGHT / 2), (-PLATE_THICKNESS / 2, -PLATE_HEIGHT / 2), (-PLATE_THICKNESS / 2, PLATE_HEIGHT / 2 - CHAMFER_WIDTH)]), PLATE_LENGTH)
pin = s3d.cylinder("pin", 2 * PIN_RADIUS, PIN_LENGTH)
pins = s3d.at(pin, z=-PIN_LENGTH)
pin2 = s3d.at(s3d.copy(pin), z=PLATE_LENGTH)
s3d.join(plate, pins, pin2)