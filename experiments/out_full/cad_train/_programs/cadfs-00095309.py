import sand3d as s3d

LEFT = -15.49
RIGHT = 111.51
BOTTOM = -28.83
TOP = 34.67
WIDTH = RIGHT - LEFT
HEIGHT = TOP - BOTTOM
DEPTH = 25.4
UPPER_SIZE = 19.0
LOWER_SIZE = 10.0
RELIEF = 1.5
LETTER_OVERLAP = 0.02

plate = s3d.at(s3d.box("Plaque", WIDTH, HEIGHT, DEPTH), z=RELIEF - LETTER_OVERLAP)
upper = s3d.extrude("Upper lettering", s3d.text("277", UPPER_SIZE), RELIEF)
lower = s3d.extrude("Lower lettering", s3d.text("ARMADALE RD", LOWER_SIZE), RELIEF)
upper_y = BOTTOM + HEIGHT * 0.63 - (BOTTOM + TOP) / 2
lower_y = BOTTOM + HEIGHT * 0.27 - (BOTTOM + TOP) / 2
upper = s3d.at(upper, x=0, y=upper_y, z=0)
lower = s3d.at(lower, x=0, y=lower_y, z=0)
s3d.join(plate, upper, lower)