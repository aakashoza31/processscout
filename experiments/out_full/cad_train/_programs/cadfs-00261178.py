import sand3d as s3d

LENGTH = 93.0
BODY_DEPTH = 20.0
EXTRUSION_DEPTH = 12.0
NOTCH_CENTER_X = 75.0
NOTCH_RADIUS = 4.0

bar = s3d.extrude("NotchedBar", s3d.poly([(0, -BODY_DEPTH), (LENGTH, -BODY_DEPTH), (LENGTH, 0), (NOTCH_CENTER_X + NOTCH_RADIUS, 0), s3d.arc(center=(NOTCH_CENTER_X, 0), r=NOTCH_RADIUS, start=0, end=-180), (0, 0)]), EXTRUSION_DEPTH)
s3d.at(bar, x=-LENGTH / 2, y=BODY_DEPTH / 2)