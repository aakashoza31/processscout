import sand3d as s3d
PLATE_WIDTH = 76.2
PLATE_HEIGHT = 45.4025
NOTCH_RADIUS = 16.51
PLATE_THICKNESS = 6.35

# Profile coordinates follow the source sketch: top edge y=0 and bottom edge y=-PLATE_HEIGHT.
plate = s3d.extrude("Plate", s3d.poly([
    (0, 0),
    (PLATE_WIDTH / 2 - NOTCH_RADIUS, 0),
    s3d.arc(center=(PLATE_WIDTH / 2, 0), r=NOTCH_RADIUS, start=180, end=360),
    (PLATE_WIDTH / 2 + NOTCH_RADIUS, 0),
    (PLATE_WIDTH, 0),
    (PLATE_WIDTH, -PLATE_HEIGHT),
    (0, -PLATE_HEIGHT),
]), PLATE_THICKNESS)
plate = s3d.at(plate, x=-PLATE_WIDTH / 2, y=PLATE_HEIGHT / 2)