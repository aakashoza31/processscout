import sand3d as s3d

PLATE_WIDTH = 152.4
PLATE_HEIGHT = 304.8
PLATE_THICKNESS = 12.7
CORNER_RADIUS = 12.7
DETAIL_DEPTH = 3.81
LARGE_WIDTH = 30.48
LARGE_HEIGHT = 30.48
LARGE_RADIUS = 8.78
SMALL_WIDTH = 10.77
SMALL_HEIGHT = 30.48
SMALL_RADIUS = 2.54

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS)
large = s3d.extrude("LargeFrontDetail", s3d.rect(LARGE_WIDTH, LARGE_HEIGHT, r=LARGE_RADIUS), DETAIL_DEPTH)
large = s3d.at(large, x=-54.77, y=57.71, z=0)
small = s3d.extrude("SmallFrontDetail", s3d.rect(SMALL_WIDTH, SMALL_HEIGHT, r=SMALL_RADIUS), DETAIL_DEPTH)
small = s3d.at(small, x=-17.19, y=57.71, z=0)
s3d.join(plate, large, small)