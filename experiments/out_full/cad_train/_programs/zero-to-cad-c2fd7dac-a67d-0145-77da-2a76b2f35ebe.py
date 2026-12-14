import sand3d as s3d
CHUTE_LENGTH = 80.0
CHUTE_WIDTH = 40.0
CHUTE_HEIGHT = 30.0
WALL_THICKNESS = 3.0
FILLET_RADIUS = 2.0
RIB_HEIGHT = 2.0
RIB_DEPTH = 5.0
RIB_SPACING = 12.0
inner_width = CHUTE_WIDTH - 2 * WALL_THICKNESS
outer = s3d.extrude("Chute", s3d.rect(CHUTE_LENGTH, CHUTE_WIDTH, r=FILLET_RADIUS), CHUTE_HEIGHT)
interior = s3d.at(s3d.box("Interior cutter", CHUTE_LENGTH + 2 * WALL_THICKNESS, inner_width, CHUTE_HEIGHT), z=WALL_THICKNESS)
s3d.cut(outer, interior)
ribs = s3d.at(s3d.box("Floor rib", RIB_DEPTH, inner_width, RIB_HEIGHT), on=s3d.grid(6, 1, RIB_SPACING).move(x=-4.5), z=WALL_THICKNESS)
s3d.join(outer, ribs)