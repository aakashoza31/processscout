import sand3d as s3d

OUTER_RADIUS = 25
NOTCH_CENTER_Y = 22.5
NOTCH_RADIUS = 2.5
THICKNESS = 2

plate = s3d.cylinder("Plate", OUTER_RADIUS * 2, THICKNESS)
s3d.hole(plate, NOTCH_RADIUS * 2, on=(0, NOTCH_CENTER_Y))