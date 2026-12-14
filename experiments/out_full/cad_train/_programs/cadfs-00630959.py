import sand3d as s3d

LEFT_X = -288.92
RIGHT_X = 308.08
BOTTOM_Y = -205.0
TOP_Y = 215.0
CORNER_RADIUS = 5.0
THICKNESS = 16.0
BAND_HEIGHT = 6.0
BAND_DEPTH = 6.0

plate = s3d.extrude("rounded_plate", s3d.rect(RIGHT_X - LEFT_X, TOP_Y - BOTTOM_Y, r=CORNER_RADIUS), THICKNESS)
plate = s3d.at(plate, x=(LEFT_X + RIGHT_X) / 2, y=(BOTTOM_Y + TOP_Y) / 2)
bands = s3d.at(s3d.box("band_cutter", RIGHT_X - LEFT_X + 2, BAND_HEIGHT, BAND_DEPTH), on=[s3d.Frame((0, y, THICKNESS - BAND_DEPTH)) for y in [187.0, 122.0, 92.0, -3.0, -68.0, -98.0, 27.0, -163.0]])
s3d.cut(plate, bands)