import sand3d as s3d

LENGTH = 81.28
END_RADIUS = 4.7625
SHAFT_RADIUS = 3.175
TAPER_LENGTH = 6.15

pin = s3d.revolve("Revolved solid", [(0, 0), (END_RADIUS, 0), (SHAFT_RADIUS, TAPER_LENGTH), (SHAFT_RADIUS, LENGTH - TAPER_LENGTH), (END_RADIUS, LENGTH), (0, LENGTH)])
pin = s3d.transform(pin, x=-LENGTH / 2, z=END_RADIUS, ry=90)