import sand3d as s3d
LENGTH = 482.6
END_SECTION = 50.8
WIDTH = 19.05
THICKNESS = 50.8
EXTRUDE_DEPTH = 25.4
HOLE_RADIUS = 4.7625
HOLE_OFFSET = 28.575
PIN_LENGTH = 9.525

outline = s3d.poly([(0, -WIDTH / 2), (LENGTH, -WIDTH / 2), (LENGTH, 0), (LENGTH - END_SECTION, 0), (LENGTH - END_SECTION, WIDTH / 2), (END_SECTION, WIDTH / 2), (END_SECTION, 0), (0, 0)])
part = s3d.extrude("ParametricPart", outline, THICKNESS)
s3d.transform(part, x=-LENGTH / 2, z=0)
s3d.hole(part, HOLE_RADIUS * 2, depth=EXTRUDE_DEPTH, on=[(HOLE_OFFSET - LENGTH / 2, 0), (LENGTH - HOLE_OFFSET - LENGTH / 2, 0)])
pin = s3d.cylinder("EndPin", HOLE_RADIUS * 2, PIN_LENGTH)
pin = s3d.at(pin, x=LENGTH / 2 + PIN_LENGTH / 2, y=0, z=THICKNESS / 2, ry=90)
s3d.join(part, pin)