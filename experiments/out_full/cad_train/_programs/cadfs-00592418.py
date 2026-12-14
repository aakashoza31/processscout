import sand3d as s3d

LENGTH = 2 * 609.6
WIDTH = 2 * 457.2
DEPTH = 914.4
OFFSET = 25.4
CHAMFER_WIDTH = 254
FILLET_RADIUS = 12.7

profile = s3d.poly([(0, -WIDTH / 2), (0, WIDTH / 2), (DEPTH, WIDTH / 2), (DEPTH, -WIDTH / 2 + CHAMFER_WIDTH), (DEPTH - CHAMFER_WIDTH, -WIDTH / 2)])
part = s3d.extrude("Part", profile, LENGTH)
part = s3d.at(part, x=LENGTH / 2, y=0, z=0, ry=-90)
s3d.soften(part, FILLET_RADIUS, angle=0.01)