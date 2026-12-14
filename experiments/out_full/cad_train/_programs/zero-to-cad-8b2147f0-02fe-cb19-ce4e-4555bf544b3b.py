import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 3.0
BELLOWS_HEIGHT = 60.0
CELL_SIDE = 4.0
HEX_DIAMETER = 2 * CELL_SIDE
CELL_DEPTH = WALL_THICKNESS + 0.5
OUTER_RADIUS = OUTER_DIAMETER / 2

bellows = s3d.cylinder("bellows", OUTER_DIAMETER, BELLOWS_HEIGHT)
inner_radius = OUTER_RADIUS - WALL_THICKNESS
inner_height = BELLOWS_HEIGHT - 2 * WALL_THICKNESS
cavity = s3d.at(s3d.cylinder("cavity", 2 * inner_radius, inner_height), z=WALL_THICKNESS)
s3d.cut(bellows, cavity)
hex_tool = s3d.at(s3d.extrude("hex_tool", s3d.polygon(6, HEX_DIAMETER), CELL_DEPTH), z=-WALL_THICKNESS / 10)
s3d.cut(bellows, hex_tool)
