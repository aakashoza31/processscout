import sand3d as s3d

INNER_RADIUS = 25.4
OUTER_RADIUS = 38.1
TUBE_LENGTH = 127.0
PLATE_SIDE = 127.0
PLATE_THICKNESS = 50.8

tube = s3d.cylinder("Tube", OUTER_RADIUS * 2, TUBE_LENGTH)
s3d.hole(tube, INNER_RADIUS * 2, depth=TUBE_LENGTH)
plate = s3d.at(s3d.box("Plate", PLATE_SIDE, PLATE_SIDE, PLATE_THICKNESS), z=TUBE_LENGTH)
s3d.join(tube, plate)
