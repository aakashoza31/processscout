import sand3d as s3d

PLATE_WIDTH = 431.8
PLATE_THICKNESS = 5.588
SMALL_HOLE_RADIUS = 1.778
plate = s3d.box("Plate", PLATE_WIDTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.hole(plate, SMALL_HOLE_RADIUS * 2, on=plate.face("top").move(x=6.503, y=194.595))