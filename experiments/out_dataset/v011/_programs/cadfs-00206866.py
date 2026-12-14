import sand3d as s3d

INNER_RADIUS = 8.875
OUTER_RADIUS = 10.375
HALF_GAP_X = 1.24
GAP_Y = 10.3
HALF_THICKNESS = 4.0
BAND_WIDTH = OUTER_RADIUS - INNER_RADIUS
GAP_EXTENT = 15.0

band = s3d.tube("C_band", OUTER_RADIUS * 2, INNER_RADIUS * 2, HALF_THICKNESS * 2)
gap = s3d.extrude("opening", s3d.poly([(0, 0), (-HALF_GAP_X * GAP_EXTENT / GAP_Y, -GAP_EXTENT), (HALF_GAP_X * GAP_EXTENT / GAP_Y, -GAP_EXTENT)]), HALF_THICKNESS * 2)
gap = s3d.at(gap, z=-HALF_THICKNESS)
s3d.cut(band, gap)
s3d.chamfer(band, 1.0, angle=25.0)
