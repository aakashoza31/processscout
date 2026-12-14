import sand3d as s3d

PLATE_WIDTH = 210.0
PLATE_LENGTH = 225.0
PLATE_THICKNESS = 25.0
UPRIGHT_HEIGHT = 95.0

plate = s3d.box("Base plate", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS)
# The named list gives the upright outline's measured XY profile coordinates in mm.
UPRIGHT_PROFILE = [
    (-71.00, -112.50),
    (-71.00, -32.50),
    s3d.arc(through=(-3.12, -4.38), to=(25.00, 63.50)),
    (105.00, 63.50),
    (105.00, 48.50),
    (38.98, 48.50),
    s3d.arc(through=(7.49, -14.99), to=(-56.00, -46.48)),
    (-56.00, -112.50),
]
upright = s3d.extrude("Curved upright", s3d.poly(UPRIGHT_PROFILE), UPRIGHT_HEIGHT, on=plate.face("top"))
s3d.join(plate, upright)