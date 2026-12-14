import sand3d as s3d

OUTER_RADIUS = 12
INNER_RADIUS = 10.9
TUBE_LENGTH = 76.2
RIB_RADIUS = 0.762
RIB_COUNT = 24

tube = s3d.cylinder("Ribbed tube", OUTER_RADIUS * 2, TUBE_LENGTH)
s3d.hole(tube, INNER_RADIUS * 2)
ribs = s3d.at(s3d.cylinder("rib", RIB_RADIUS * 2, TUBE_LENGTH), on=s3d.ring(RIB_COUNT, OUTER_RADIUS))
s3d.join(tube, ribs)