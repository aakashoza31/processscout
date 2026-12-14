import sand3d as s3d
PLATE_WIDTH = 50.0
PLATE_HEIGHT = 50.0
CORNER_RADIUS = 5.0
PLATE_THICKNESS = 0.4
PIN_RADIUS = 1.5
PIN_HEIGHT = 20.0
plate = s3d.extrude("Plate and pins", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS)
def pin_column(x, y_offset):
    pin = s3d.cylinder("pin", 2 * PIN_RADIUS, PIN_HEIGHT)
    copies = s3d.at(pin, on=s3d.grid(1, 4, 0, 13.2).move(x=x, y=y_offset), z=PLATE_THICKNESS)
    s3d.join(plate, copies)
pin_column(-20.0, -0.2)
pin_column(-7.0, -0.1)
pin_column(6.0, 0.0)
pin_column(19.0, 0.1)