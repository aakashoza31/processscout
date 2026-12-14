import sand3d as s3d

DIAMETER = 90
THICKNESS = 8
CHAMFER = 1.5
BAR_WIDTH = 6
BAR_LENGTH = 30
GROOVE_DEPTH = 5
GROOVE_WIDTH = 2

plate = s3d.box("DiscWithXMount", DIAMETER, DIAMETER, THICKNESS)
s3d.chamfer(plate, CHAMFER)
bar_a = s3d.extrude("socket bar", s3d.rect(BAR_WIDTH, BAR_LENGTH), THICKNESS + 2 * THICKNESS, both=True)
bar_b = s3d.extrude("socket bar", s3d.rect(BAR_LENGTH, BAR_WIDTH), THICKNESS + 2 * THICKNESS, both=True)
s3d.cut(plate, bar_a, bar_b)
groove = s3d.cylinder("peripheral groove", 2 * (DIAMETER / 2 - GROOVE_DEPTH), GROOVE_WIDTH)
s3d.at(groove, z=(THICKNESS - GROOVE_WIDTH) / 2)
s3d.cut(plate, groove)