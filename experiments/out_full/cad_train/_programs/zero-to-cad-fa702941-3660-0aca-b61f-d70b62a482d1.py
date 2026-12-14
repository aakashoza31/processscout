import sand3d as s3d
OUTER_WIDTH = 60
OUTER_HEIGHT = 30
LENGTH = 100
WALL_THICKNESS = 4
CHANNEL_WIDTH = 30
CHANNEL_HEIGHT = 12
GROOVE_WIDTH = 2
GROOVE_DEPTH = 2
CLAMP_HOLE_DIA = 5
CLAMP_HOLE_SPACING = 20
CLAMP_ROWS = 2
rail = s3d.box("Rail", OUTER_WIDTH, OUTER_HEIGHT, LENGTH)
s3d.pocket(rail, s3d.rect(CHANNEL_WIDTH, CHANNEL_HEIGHT), depth=LENGTH + WALL_THICKNESS, on=rail.face("top"))
s3d.pocket(rail, s3d.rect(GROOVE_WIDTH, GROOVE_DEPTH), depth=GROOVE_DEPTH, on=rail.face("top").move(y=OUTER_HEIGHT / 2 - GROOVE_DEPTH / 2))
hole_center_offset = OUTER_WIDTH / 2 - WALL_THICKNESS - CLAMP_HOLE_DIA / 2
hole_edge_position = hole_center_offset - CLAMP_HOLE_SPACING / 2
hole_y = hole_edge_position
hole_z = LENGTH / 2 - CLAMP_HOLE_SPACING / 2
s3d.hole(rail, CLAMP_HOLE_DIA, depth=OUTER_WIDTH + WALL_THICKNESS, on=s3d.grid(2, 2, CLAMP_HOLE_SPACING, CLAMP_HOLE_SPACING).move(y=hole_y, z=hole_z).turn(ry=90))