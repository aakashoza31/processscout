import sand3d as s3d
BRACKET_LENGTH = 80
BRACKET_WIDTH = 40
THICKNESS = 8
WALL_THICKNESS = 5
HOLE_DIAMETER = 5
HOLE_DEPTH = 6
RIB_HEIGHT = 6
RIB_THICKNESS = 3
CHAMFER_DIST = 1

base_shift = RIB_THICKNESS / 2
outer = s3d.extrude("bracket ring", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH, chamfer=CHAMFER_DIST), THICKNESS, on=s3d.Frame((0, 0, base_shift)))
inner = s3d.extrude("opening", s3d.rect(BRACKET_LENGTH - 2 * WALL_THICKNESS, BRACKET_WIDTH - 2 * WALL_THICKNESS, chamfer=CHAMFER_DIST), THICKNESS, on=s3d.Frame((0, 0, base_shift)))
s3d.cut(outer, inner)
rib = s3d.at(s3d.box("interior rib", BRACKET_LENGTH - 2 * WALL_THICKNESS, RIB_HEIGHT, RIB_THICKNESS), z=0)
s3d.join(outer, rib)
hole_positions = [(BRACKET_LENGTH / 2 - WALL_THICKNESS - 10, BRACKET_WIDTH / 2 - WALL_THICKNESS - 10), (-BRACKET_LENGTH / 2 + WALL_THICKNESS + 10, BRACKET_WIDTH / 2 - WALL_THICKNESS - 10), (BRACKET_LENGTH / 2 - WALL_THICKNESS - 10, -BRACKET_WIDTH / 2 + WALL_THICKNESS + 10), (-BRACKET_LENGTH / 2 + WALL_THICKNESS + 10, -BRACKET_WIDTH / 2 + WALL_THICKNESS + 10), (0, 0)]
s3d.hole(outer, HOLE_DIAMETER, on=[s3d.Frame((x, y, base_shift + THICKNESS)) for x, y in hole_positions], depth=HOLE_DEPTH)