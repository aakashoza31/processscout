import sand3d as s3d

CHUTE_LENGTH = 80.0
CHUTE_RADIUS = 30.0
WALL_THICKNESS = 3.0
OUTLET_RADIUS = 12.0

outer = s3d.box("Chute", CHUTE_LENGTH, CHUTE_RADIUS * 2, CHUTE_RADIUS * 2)
inner = s3d.at(s3d.box("Cavity", CHUTE_LENGTH - 2 * WALL_THICKNESS, CHUTE_RADIUS * 2 - 2 * WALL_THICKNESS, CHUTE_RADIUS * 2 - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, inner)
outlet = s3d.at(s3d.sphere("Outlet", OUTLET_RADIUS * 2), x=CHUTE_LENGTH / 2 - OUTLET_RADIUS, z=CHUTE_RADIUS * 2 - OUTLET_RADIUS)
s3d.cut(outer, outlet)