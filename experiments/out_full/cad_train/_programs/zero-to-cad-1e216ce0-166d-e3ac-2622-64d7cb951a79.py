import sand3d as s3d

BASE_RADIUS = 20.0
TOP_SIDE = 40.0
TOP_RADIUS = TOP_SIDE / (2 * (2 ** 0.5))
HEIGHT = 60.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 25.0

shell = s3d.loft("LoftedShell", s3d.at(s3d.circle(BASE_RADIUS * 2)), s3d.at(s3d.circle(2 * (BASE_RADIUS + (TOP_RADIUS - BASE_RADIUS) * 0.33)), z=HEIGHT / 3), s3d.at(s3d.circle(2 * (BASE_RADIUS + (TOP_RADIUS - BASE_RADIUS) * 0.66)), z=2 * HEIGHT / 3), s3d.at(s3d.polygon(8, TOP_RADIUS * 2), z=HEIGHT))
s3d.hole(shell, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))