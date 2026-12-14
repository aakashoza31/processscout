import sand3d as s3d

ROD_LENGTH = 609.6
SECTION_WIDTH = 50.8
CORNER_RADIUS = 6.35
END_BEVEL_LENGTH = 25.4

# The source rod runs along X and is centred across Y and Z; construct its
# section in XY, then orient the extrusion along X.
body = s3d.extrude("RoundedRod", s3d.rect(SECTION_WIDTH, SECTION_WIDTH, r=CORNER_RADIUS), ROD_LENGTH)
body = s3d.at(body, rx=90, rz=90)
