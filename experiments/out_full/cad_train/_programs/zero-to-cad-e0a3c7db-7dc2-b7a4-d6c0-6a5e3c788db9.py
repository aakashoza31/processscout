import sand3d as s3d

WIDTH = 80.0
DEPTH = 30.0
HEIGHT = 40.0
WALL_THICKNESS = 3.0
CHAMFER = 0.5
TAPER_ANGLE = -5.0
RIB_COUNT = 4
RIB_WIDTH = 8.0
RIB_HEIGHT = 6.0
RIB_SPACING = 12.0
HOLE_DIA = 4.0
HEAD_DIA = 8.0
HEAD_ANGLE = 90.0
BLIND_DEPTH = 20.0
OFFSET_X = 20.0
OFFSET_Y_START = 15.0
OFFSET_Y_SPACING = 20.0
THROUGH_HOLE_DIA = 5.0
THROUGH_HOLE_OFFSET = 12.0

housing = s3d.box("Housing", WIDTH, DEPTH, HEIGHT)
cavity = s3d.at(s3d.box("Cavity", WIDTH - 2 * WALL_THICKNESS, DEPTH - 2 * WALL_THICKNESS, HEIGHT - WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(housing, cavity)
s3d.chamfer(housing, CHAMFER)

rib_start_x = -WIDTH / 2 + RIB_SPACING
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, DEPTH, RIB_HEIGHT), x=rib_start_x, z=HEIGHT - RIB_HEIGHT / 2)
ribs = [ribs]
for i in range(1, RIB_COUNT):
    ribs.append(s3d.at(s3d.box("Rib", RIB_WIDTH, DEPTH, RIB_HEIGHT), x=rib_start_x + i * RIB_SPACING, z=HEIGHT - RIB_HEIGHT / 2))
s3d.join(housing, ribs)

s3d.hole(housing, HOLE_DIA, depth=BLIND_DEPTH + 1.0, csk=(HEAD_DIA, HEAD_ANGLE), on=[(OFFSET_X, OFFSET_Y_START), (OFFSET_X, OFFSET_Y_START + OFFSET_Y_SPACING)])
s3d.hole(housing, THROUGH_HOLE_DIA, on=[s3d.Frame((0, 0, HEIGHT / 2 + THROUGH_HOLE_OFFSET), normal=(1, 0, 0)), s3d.Frame((0, 0, HEIGHT / 2 - THROUGH_HOLE_OFFSET), normal=(1, 0, 0))])