import sand3d as s3d

PLATE_WIDTH = 65.0
PLATE_HEIGHT = 30.0
PLATE_THICKNESS = 1.35
FEATURE_HEIGHT = 1.5
LEFT_FEATURE_HEIGHT = 1.0
TALL_FEATURE_HEIGHT = 3.2
HOLE_DIAMETER = 3.3
HOLE_DEPTH = 9.0
HOLE_X = 28.5
HOLE_Y = 11.0

base = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
e5 = s3d.at(s3d.extrude("E5", s3d.rect(11.2, 7.5), TALL_FEATURE_HEIGHT), x=19.7, y=11.75, z=PLATE_THICKNESS)
e6 = s3d.at(s3d.extrude("E6", s3d.rect(15.3, 11.9), FEATURE_HEIGHT), x=27.4, y=-1.55, z=PLATE_THICKNESS)
e7 = s3d.at(s3d.extrude("E7", s3d.rect(7.8, 5.5), FEATURE_HEIGHT), x=-21.6, y=13.25, z=PLATE_THICKNESS)
e8 = s3d.at(s3d.extrude("E8", s3d.rect(7.8, 5.5), FEATURE_HEIGHT), x=-8.6, y=13.25, z=PLATE_THICKNESS)
e9 = s3d.at(s3d.extrude("E9", s3d.rect(4.4, 16.8), LEFT_FEATURE_HEIGHT), x=-31.3, y=-0.1, z=PLATE_THICKNESS)
s3d.join(base, e5, e6, e7, e8, e9)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(2, 2, 57.0, 22.0))