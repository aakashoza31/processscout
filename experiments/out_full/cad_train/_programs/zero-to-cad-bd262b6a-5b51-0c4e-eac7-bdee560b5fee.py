import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
PLATE_THICKNESS = 8.0
DOME_RADIUS = 12.0
CHAMFER = 0.2
KNURL_WIDTH = 3.0
KNURL_DEPTH = 1.0
KNURL_PITCH = 8.0

plate = s3d.at(s3d.extrude("base_plate", s3d.circle(OUTER_DIAMETER), PLATE_THICKNESS), z=PLATE_THICKNESS / 2)
s3d.hole(plate, INNER_DIAMETER)
dome = s3d.at(s3d.sphere("dome", 2 * DOME_RADIUS), z=-DOME_RADIUS - PLATE_THICKNESS / 2)
clip = s3d.at(s3d.cylinder("dome_clip", INNER_DIAMETER + 0.01, 2 * PLATE_THICKNESS), z=0)
s3d.intersect(dome, clip)
s3d.join(plate, dome)

knurl_count = 31
blocks = s3d.at(s3d.extrude("knurls", s3d.rect(KNURL_DEPTH, KNURL_WIDTH, chamfer=CHAMFER), PLATE_THICKNESS), on=s3d.ring(knurl_count, OUTER_DIAMETER / 2 - KNURL_DEPTH / 2), z=PLATE_THICKNESS / 2)
s3d.join(plate, blocks)