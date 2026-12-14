import sand3d as s3d

OUTER_RADIUS = 40.0
THICKNESS = 10.0
OCTAGON_DIAMETER = 20.0
TRIANGLE_BASE = 15.0
TRIANGLE_RADIAL_DEPTH = 20.0
CHAMFER_DISTANCE = 0.5

part = s3d.cylinder("Part", OUTER_RADIUS * 2, THICKNESS)
octagon = s3d.extrude("octagon cutter", s3d.polygon(8, OCTAGON_DIAMETER), THICKNESS + 2 * (THICKNESS / 10))
octagon = s3d.at(octagon, rz=90, z=-(THICKNESS / 10))
part = s3d.cut(part, octagon)
triangle = s3d.extrude("triangle cutter", s3d.polygon(3, TRIANGLE_BASE), THICKNESS + 2 * (THICKNESS / 10))
triangle = s3d.at(triangle, rz=270, z=-(THICKNESS / 10))
part = s3d.cut(part, s3d.at(triangle, on=s3d.ring(12, OUTER_RADIUS - TRIANGLE_RADIAL_DEPTH / 2)))
part = s3d.chamfer(part, CHAMFER_DISTANCE)