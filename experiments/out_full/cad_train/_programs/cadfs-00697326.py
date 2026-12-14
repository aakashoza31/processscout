import sand3d as s3d

OUTER_RADIUS = 50.8
DISC_THICKNESS = 3.175
TEXT_HEIGHT = 0.8
TEXT_SIZE = 3.175

# Build the disc as a shallow circular extrusion.
disc = s3d.extrude("Decimal Conversion Clock", s3d.circle(OUTER_RADIUS * 2), DISC_THICKNESS)

# Raise centered lettering from the upper face, turned as in the source.
lettering = s3d.extrude("Lettering", s3d.text("Decimal Conversion Clock", TEXT_SIZE), TEXT_HEIGHT)
lettering = s3d.at(lettering, z=DISC_THICKNESS, rz=180)
s3d.join(disc, lettering)