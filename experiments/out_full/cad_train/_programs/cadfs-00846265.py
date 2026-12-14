import sand3d as s3d

HEIGHT = 60.0
BASE_HALF_X = 36.0
BASE_HALF_Y = 25.0
TOP_HALF_X = 50.02
TOP_HALF_Y = 38.98
WALL_THICKNESS = 1.0
CORNER_RADIUS = 15.0

outer_bottom = s3d.at(s3d.rect(2 * BASE_HALF_X, 2 * BASE_HALF_Y, r=CORNER_RADIUS), z=0)
outer_top = s3d.at(s3d.rect(2 * TOP_HALF_X, 2 * TOP_HALF_Y, r=CORNER_RADIUS), z=HEIGHT)
outer = s3d.loft("TaperedShell", outer_bottom, outer_top)
inner_bottom = s3d.at(s3d.rect(2 * (BASE_HALF_X - WALL_THICKNESS), 2 * (BASE_HALF_Y - WALL_THICKNESS), r=CORNER_RADIUS - WALL_THICKNESS), z=WALL_THICKNESS)
inner_top = s3d.at(s3d.rect(2 * (TOP_HALF_X - WALL_THICKNESS), 2 * (TOP_HALF_Y - WALL_THICKNESS), r=CORNER_RADIUS - WALL_THICKNESS), z=HEIGHT)
void = s3d.loft("Cavity", inner_bottom, inner_top)
s3d.cut(outer, void)