import sand3d as s3d

OUTER_WIDTH = 60.0
OUTER_HEIGHT = 40.0
WALL_THICKNESS = 5.0
LENGTH = 80.0
TAPER_ANGLE = 8.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
HOLE_ROWS = 2
RIB_WIDTH = 6.0
RIB_HEIGHT = 10.0
RIB_DEPTH = 4.0

Y_SHIFT = RIB_DEPTH / 2
outer = s3d.at(s3d.extrude("outer", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), LENGTH, taper=TAPER_ANGLE), y=-Y_SHIFT)
inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS
inner_height = OUTER_HEIGHT - WALL_THICKNESS
inner = s3d.at(s3d.extrude("inner", s3d.rect(inner_width, inner_height), LENGTH + WALL_THICKNESS, taper=TAPER_ANGLE), y=-Y_SHIFT, z=WALL_THICKNESS)
outer = s3d.cut(outer, inner)
hole_frames = [s3d.Frame((0, -HOLE_SPACING / 2 - Y_SHIFT, LENGTH / 2 - HOLE_SPACING / 2), normal=(1, 0, 0)), s3d.Frame((0, HOLE_SPACING / 2 - Y_SHIFT, LENGTH / 2 - HOLE_SPACING / 2), normal=(1, 0, 0)), s3d.Frame((0, -HOLE_SPACING / 2 - Y_SHIFT, LENGTH / 2 + HOLE_SPACING / 2), normal=(1, 0, 0)), s3d.Frame((0, HOLE_SPACING / 2 - Y_SHIFT, LENGTH / 2 + HOLE_SPACING / 2), normal=(1, 0, 0))]
s3d.hole(outer, HOLE_DIAMETER, depth=OUTER_WIDTH + 2 * WALL_THICKNESS, on=hole_frames)
rib = s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT)
rib = s3d.at(rib, y=OUTER_HEIGHT / 2, z=LENGTH / 2 - RIB_HEIGHT / 2)
s3d.join(outer, rib)