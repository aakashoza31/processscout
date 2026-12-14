import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_HEIGHT = 10.0
PIN_EXTRA_LENGTH = 5.0
PIN_D = 4.0

plate = s3d.box("Plate", BASE_LENGTH, BASE_WIDTH, BASE_HEIGHT)
pin = s3d.at(s3d.cylinder("Pin", PIN_D, BASE_HEIGHT + 2 * PIN_EXTRA_LENGTH), x=-30.0, z=-PIN_EXTRA_LENGTH)
s3d.join(plate, pin)