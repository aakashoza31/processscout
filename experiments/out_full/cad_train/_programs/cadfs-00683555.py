import sand3d as s3d

OUTER_HALF_WIDTH = 63.5
OUTER_HALF_HEIGHT = 38.1
CORNER_RADIUS = 12.7
BAR_LENGTH = 762.0
PLATE_HALF_WIDTH = 50.8
PLATE_LENGTH = 127.0
PLATE_THICKNESS = 6.35
CHAMFER_WIDTH = 2.54

bar = s3d.extrude("rounded_bar", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_HEIGHT, r=CORNER_RADIUS), BAR_LENGTH, both=True)
bar = s3d.at(bar, rx=90, z=OUTER_HALF_HEIGHT)
plate = s3d.box("end_plate", 2 * PLATE_HALF_WIDTH, PLATE_LENGTH, PLATE_THICKNESS)
plate = s3d.chamfer(plate, CHAMFER_WIDTH)
plate = s3d.at(plate, y=-(BAR_LENGTH - PLATE_LENGTH) / 2, z=2 * OUTER_HALF_HEIGHT)
s3d.join(bar, plate)