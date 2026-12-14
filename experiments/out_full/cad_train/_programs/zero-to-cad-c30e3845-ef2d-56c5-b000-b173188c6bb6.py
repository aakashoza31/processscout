import sand3d as s3d
OUTER_WIDTH = 60.0
OUTER_DEPTH = 40.0
WALL_THICKNESS = 2.0
HEIGHT = 30.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 20.0
SLOT_OFFSET = 5.0
CHAMFER = 0.5
HOLE_DIAMETER = 3.0
HOLE_SPACING = 15.0
RIB_THICKNESS = 1.5
RIB_HEIGHT = 10.0

outer = s3d.box("Outer", OUTER_WIDTH, OUTER_DEPTH, HEIGHT)
inner = s3d.box("Inner cavity", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_DEPTH - 2 * WALL_THICKNESS, HEIGHT)
s3d.cut(outer, inner)
rib_start_x = -OUTER_WIDTH / 2 + WALL_THICKNESS
rib_length = OUTER_DEPTH - 2 * WALL_THICKNESS
rib = s3d.at(s3d.box("Internal rib", rib_length, RIB_THICKNESS, RIB_HEIGHT), x=rib_start_x + rib_length / 2, z=HEIGHT / 2 - RIB_HEIGHT / 2)
s3d.join(outer, rib)