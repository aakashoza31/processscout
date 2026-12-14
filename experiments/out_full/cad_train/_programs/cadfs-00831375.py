import sand3d as s3d

OUTER_RADIUS = 58.42
INNER_RADIUS = 50.65
THICKNESS = 16.51
OFFSET = 25.4
SEGMENTS = 192

annulus = s3d.tube("Annular solid", OUTER_RADIUS * 2, INNER_RADIUS * 2, THICKNESS)
s3d.at(annulus, z=OFFSET - THICKNESS / 2)