import sand3d as s3d

BAR_WIDTH = 2 * 25.4
BAR_THICKNESS = 2 * 12.7
BAR_HEIGHT = 254
ENGRAVING_DEPTH = 6.35
DIGIT_SIZE = 40

bar = s3d.box("Engraved bar", BAR_WIDTH, BAR_THICKNESS, BAR_HEIGHT)
for digit, z_position in (("2", 175), ("1", 105)):
    profile = s3d.text(digit, DIGIT_SIZE)
    cutter = s3d.extrude("Digit cutter", profile, ENGRAVING_DEPTH)
    cutter = s3d.at(cutter, x=0, y=-BAR_THICKNESS / 2 + ENGRAVING_DEPTH, z=z_position, rx=90)
    s3d.cut(bar, cutter)
