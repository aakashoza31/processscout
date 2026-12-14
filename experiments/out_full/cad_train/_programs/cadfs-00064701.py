import sand3d as s3d

INNER_DIAMETER = 19.05
OUTER_DIAMETER = 31.75
TUBE_LENGTH = 127
COLLAR_DEPTH = 12.7
SCALE_FACTOR = 0.5

body = s3d.tube("Body", OUTER_DIAMETER, INNER_DIAMETER, TUBE_LENGTH)
upper = s3d.at(s3d.tube("Upper body", OUTER_DIAMETER, INNER_DIAMETER, TUBE_LENGTH), z=TUBE_LENGTH + COLLAR_DEPTH)
s3d.join(body, upper)
collar = s3d.extrude("Hexagonal collar", s3d.polygon(6, OUTER_DIAMETER), COLLAR_DEPTH)
collar = s3d.at(collar, z=TUBE_LENGTH, rz=-31.6)
s3d.join(body, collar)
scaled = s3d.tube("Scaled body", OUTER_DIAMETER * SCALE_FACTOR, INNER_DIAMETER * SCALE_FACTOR, TUBE_LENGTH * SCALE_FACTOR)
s3d.join(body, scaled)