import sand3d as s3d

PART_LENGTH = 83.0072
PART_WIDTH = 32.004
PART_HEIGHT = 43.0022
TEXT_HEIGHT = 1.27
TEXT_SIZE = 8.0

part = s3d.box("Part", PART_LENGTH, PART_WIDTH, PART_HEIGHT)
lettering = s3d.extrude("Bluesea 8255", s3d.text("Bluesea\n8255", TEXT_SIZE), TEXT_HEIGHT)
lettering = s3d.at(lettering, z=PART_HEIGHT)
s3d.join(part, lettering)