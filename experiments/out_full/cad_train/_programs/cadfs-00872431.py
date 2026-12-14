import sand3d as s3d

PLATE_RADIUS = 30
PLATE_THICKNESS = 5
HOLE_RADIUS = 2.5
PIN_RADIUS = 2.5
PIN_OFFSET = 22.5
PIN_LENGTH = 10

plate = s3d.at(s3d.cylinder("plate", PLATE_RADIUS * 2, PLATE_THICKNESS), z=PIN_LENGTH)
s3d.hole(plate, HOLE_RADIUS * 2)
pin = s3d.at(s3d.cylinder("pin", PIN_RADIUS * 2, PIN_LENGTH), x=PIN_OFFSET, z=0)