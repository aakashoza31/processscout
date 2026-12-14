import sand3d as s3d

HALF_BASE = 5.5
RAIL_EXTENSION = 3.0
BASE_HEIGHT = 1.0
RAIL_HEIGHT = 3.0
EDGE_RADIUS = 0.5
BEVEL_SEGMENTS = 3

base = s3d.box("Base", 2 * HALF_BASE, 2 * HALF_BASE, BASE_HEIGHT)
rail = s3d.box("Rail", RAIL_EXTENSION + EDGE_RADIUS / 50, 2 * HALF_BASE, RAIL_HEIGHT)
rail = s3d.at(rail, x=-(HALF_BASE + RAIL_EXTENSION / 2 - EDGE_RADIUS / 100), z=0)
other_rail = s3d.transform(s3d.copy(rail), mirror="x")
base = s3d.join(base, rail, other_rail)
base = s3d.fillet(base, EDGE_RADIUS, edges="all")