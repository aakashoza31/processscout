import sand3d as s3d

COVER_DIAMETER = 80.0
COVER_THICKNESS = 8.0

cover = s3d.cylinder("Cover", COVER_DIAMETER, COVER_THICKNESS)
cover = s3d.cut(cover, s3d.at(s3d.box("RectangularCut", 4, 6, COVER_THICKNESS + COVER_THICKNESS / 2), z=0))