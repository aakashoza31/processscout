import sand3d as s3d
PLATE_RADIUS = 25.4
PLATE_THICKNESS = 3.175
RIM_OUTER_RADIUS = 24.13
RIM_INNER_RADIUS = 22.86
RAISED_HEIGHT = 2.54
plate = s3d.cylinder("Plate", PLATE_RADIUS * 2, PLATE_THICKNESS)
rim = s3d.tube("Raised rim", RIM_OUTER_RADIUS * 2, RIM_INNER_RADIUS * 2, RAISED_HEIGHT)
rim = s3d.at(rim, z=PLATE_THICKNESS)
s3d.join(plate, rim)
