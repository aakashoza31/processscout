import sand3d as s3d

HEX_FLAT_DISTANCE = 80.0
HEX_THICKNESS = 10.0
WALL_THICKNESS = 2.0

shell = s3d.extrude("Hexagonal shell", s3d.polygon(6, HEX_FLAT_DISTANCE), HEX_THICKNESS)
inner = s3d.extrude("Inner hexagonal tool", s3d.polygon(6, HEX_FLAT_DISTANCE - 2 * WALL_THICKNESS), HEX_THICKNESS)
s3d.cut(shell, inner)
