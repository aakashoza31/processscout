import sand3d as s3d

PLATE_SIDE = 304.8
PLATE_THICKNESS = 25.4
X_PARTITION = 127.0
X_PARTITION_2 = 139.7
STRIP_HEIGHT = 22.86
RIGHT_HEIGHT = 20.32
SPLINE_HEIGHT = 50.8
SPLINE_OFFSET = 25.4

plate = s3d.box("FeatureSolid", PLATE_SIDE, PLATE_SIDE, PLATE_THICKNESS)
strip = s3d.at(s3d.box("PartitionStrip", X_PARTITION_2 - X_PARTITION, PLATE_SIDE, STRIP_HEIGHT), x=(X_PARTITION + X_PARTITION_2) / 2 - PLATE_SIDE / 2, y=0, z=PLATE_THICKNESS)
right = s3d.at(s3d.box("RightRaisedRegion", PLATE_SIDE - X_PARTITION_2, PLATE_SIDE, RIGHT_HEIGHT), x=(X_PARTITION_2 + PLATE_SIDE) / 2 - PLATE_SIDE / 2, y=0, z=PLATE_THICKNESS)
# Original closed spline-sketch control points in plate XY coordinates, rounded to 0.01 mm.
spline_sketch_points = [(53.31, 156.55), (67.76, 169.80), (156.90, 162.17), (181.79, 168.19), (186.61, 169.00), (187.81, 166.99), (159.71, 154.14), (110.32, 156.55), (79.81, 138.48), (57.32, 140.89)]
spline_outline = s3d.spline(spline_sketch_points, closed=True)
feature = s3d.at(s3d.extrude("SplineFeature", spline_outline, SPLINE_HEIGHT), x=-PLATE_SIDE / 2, y=-PLATE_SIDE / 2, z=PLATE_THICKNESS + SPLINE_OFFSET)
s3d.join(plate, strip, right, feature)