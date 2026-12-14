import sand3d as s3d

PLATE_WIDTH = 152.5
PLATE_HEIGHT = 96.0
PLATE_THICKNESS = 0.9
FEATURE_DEPTH = 0.6
LARGE_DIAMETER = 30.0
SMALL_HOLE_DIAMETER = 5.0

plate = s3d.box("ParametricPlate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
plate = s3d.at(plate, z=FEATURE_DEPTH)
disks = s3d.at(s3d.cylinder("underside_feature", LARGE_DIAMETER, FEATURE_DEPTH + 0.01), on=[s3d.Frame((-58.25, -30.0, 0)), s3d.Frame((-19.4, -30.0, 0)), s3d.Frame((19.45, -30.0, 0)), s3d.Frame((58.3, -30.0, 0)), s3d.Frame((-38.85, 0.0, 0)), s3d.Frame((0.0, 0.0, 0)), s3d.Frame((38.85, 0.0, 0)), s3d.Frame((-58.25, 30.0, 0)), s3d.Frame((-19.4, 30.0, 0)), s3d.Frame((19.45, 30.0, 0)), s3d.Frame((58.3, 30.0, 0))])
s3d.join(plate, disks)
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=[s3d.Frame((-72.25, -44.0, 0)), s3d.Frame((-72.25, 44.0, 0)), s3d.Frame((72.25, -44.0, 0)), s3d.Frame((72.25, 44.0, 0)), s3d.Frame((-19.425, 0.0, 0)), s3d.Frame((19.425, 0.0, 0))])