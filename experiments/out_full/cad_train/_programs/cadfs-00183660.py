import sand3d as s3d

PLATE_WIDTH = 80
PLATE_HEIGHT = 280
PLATE_DEPTH = 30
LUG_WIDTH = 21.5 * 2
LUG_HEIGHT = 30
LUG_PROJECTION = 26

plate = s3d.at(s3d.box("Plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_HEIGHT), y=13)
lugs = s3d.at(s3d.box("Lug", LUG_WIDTH, LUG_PROJECTION, LUG_HEIGHT), on=[s3d.Frame((0, -15, 80)), s3d.Frame((0, -15, 170))])
s3d.join(plate, lugs)
