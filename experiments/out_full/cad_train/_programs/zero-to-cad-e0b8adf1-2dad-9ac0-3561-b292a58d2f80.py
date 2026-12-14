import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 20.0
WALL_THICKNESS = 2.0
RIB_THICKNESS = 3.0
RIB_COUNT = 3
FILLET_RADIUS = 2.0
CAVITY_DEPTH = 2.0
CAVITY_MARGIN = 4.0

inner_length = OUTER_LENGTH - 2 * WALL_THICKNESS
inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS
rib_height = OUTER_HEIGHT - WALL_THICKNESS - WALL_THICKNESS - 1.0
rib_spacing = (inner_width - 2 * WALL_THICKNESS - RIB_COUNT * RIB_THICKNESS) / (RIB_COUNT - 1)
rib_centres = [-inner_width / 2 + WALL_THICKNESS + RIB_THICKNESS / 2, -inner_width / 2 + WALL_THICKNESS + RIB_THICKNESS / 2 + RIB_THICKNESS + rib_spacing, -inner_width / 2 + WALL_THICKNESS + RIB_THICKNESS / 2 + 2 * (RIB_THICKNESS + rib_spacing)]
outer = s3d.extrude("housing outer", s3d.rect(OUTER_LENGTH, OUTER_WIDTH, r=FILLET_RADIUS), OUTER_HEIGHT)
inner = s3d.extrude("housing interior", s3d.rect(inner_length, inner_width, r=FILLET_RADIUS), OUTER_HEIGHT)
housing = s3d.cut(outer, inner)
rib = s3d.box("rib", RIB_THICKNESS, inner_length, rib_height)
ribs = s3d.at(rib, on=[s3d.Frame((0, y, WALL_THICKNESS)) for y in rib_centres])
s3d.join(housing, ribs)