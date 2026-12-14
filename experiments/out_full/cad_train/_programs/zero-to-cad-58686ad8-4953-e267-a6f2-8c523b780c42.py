import sand3d as s3d

OUTER_SIZE = 100.0
WALL_THICKNESS = 2.0
COVER_THICKNESS = 5.0
GUSSET_HEIGHT = 8.0
GUSSET_THICKNESS = 3.0
HOLE_WIDTH = 5.0
HOLE_HEIGHT = 10.0
HOLE_RADIUS = 30.0
HOLE_COUNT = 12
CHAMFER_SIZE = 0.8

inner_size = OUTER_SIZE - 2 * WALL_THICKNESS
half = OUTER_SIZE / 2
plate = s3d.extrude("plate", s3d.rect(OUTER_SIZE, OUTER_SIZE), COVER_THICKNESS)
opening = s3d.extrude("opening", s3d.rect(inner_size, inner_size), COVER_THICKNESS + 2)
s3d.cut(plate, s3d.at(opening, z=-1))
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")
gussets = s3d.at(s3d.box("corner gussets", GUSSET_THICKNESS, GUSSET_THICKNESS, GUSSET_HEIGHT), on=s3d.grid(2, 2, OUTER_SIZE-GUSSET_THICKNESS, OUTER_SIZE-GUSSET_THICKNESS), z=COVER_THICKNESS)
s3d.join(plate, gussets)