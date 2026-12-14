import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
THICKNESS = 10.0
CHAMFER_DISTANCE = 1.0
HUB_RADIUS = 10.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = OUTER_DIAMETER / 2 - 5.0

hex_prism = s3d.extrude("hex prism", s3d.polygon(6, OUTER_DIAMETER), THICKNESS)
s3d.chamfer(hex_prism, CHAMFER_DISTANCE)
annulus = s3d.tube("annulus", OUTER_DIAMETER, INNER_DIAMETER, THICKNESS)
s3d.intersect(hex_prism, annulus)
s3d.delete(annulus)
hub = s3d.at(s3d.cylinder("hub", HUB_RADIUS * 2, THICKNESS / 2), z=THICKNESS / 2)
s3d.hole(hex_prism, HOLE_DIAMETER, on=s3d.ring(6, HOLE_OFFSET))