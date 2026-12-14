import sand3d as s3d

PLATE_WIDTH = 609.6
PLATE_DEPTH = 609.6
PLATE_THICKNESS = 19.05
SLOT_WIDTH = 19.05
SLOT_LENGTH = 76.2

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
# Slot-center offsets from the plate centre, taken from the four source slot bounds.
SLOT_FRAMES = [
    s3d.Frame((-273.17, 223.16, PLATE_THICKNESS)),
    s3d.Frame((-273.17, 388.26, PLATE_THICKNESS)),
    s3d.Frame((260.47, 223.16, PLATE_THICKNESS)),
    s3d.Frame((260.47, 388.26, PLATE_THICKNESS)),
]
s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=PLATE_THICKNESS, on=SLOT_FRAMES)