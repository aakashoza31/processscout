import sand3d as s3d

OUTER_DIAMETER = 80.0
COVER_THICKNESS = 10.0
HEX_ACROSS_FLATS = 80.0

bottom = s3d.polygon(6, HEX_ACROSS_FLATS)
top = s3d.circle(OUTER_DIAMETER)
cover = s3d.loft("Loft", s3d.at(bottom, z=0), s3d.at(top, z=COVER_THICKNESS))