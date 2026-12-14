import sand3d as s3d

RAIL_LENGTH = 100.0
RAIL_WIDTH = 30.0
RAIL_HEIGHT = 20.0
BASE_THICKNESS = 8.0
CHAMFER_DISTANCE = 1.0
OR_GROOVE_RADIUS = 6.0
OR_GROOVE_DEPTH = 2.0
THREAD_HOLE_DIAMETER = 6.0
HOLE_SPACING = 20.0
HOLE_OFFSET = 10.0

rail = s3d.extrude("rail", s3d.rect(RAIL_WIDTH, RAIL_HEIGHT, chamfer=CHAMFER_DISTANCE), RAIL_LENGTH)
pocket_depth = RAIL_LENGTH * 0.4
pocket_extra_depth = CHAMFER_DISTANCE
pocket_height = RAIL_HEIGHT - 4
pocket = s3d.at(s3d.box("side pocket", pocket_depth + pocket_extra_depth, BASE_THICKNESS, pocket_height), x=RAIL_WIDTH / 2 - pocket_depth / 2 + pocket_extra_depth, z=(RAIL_LENGTH - pocket_height) / 2)
s3d.cut(rail, pocket)

side = s3d.Frame((0, RAIL_HEIGHT / 2, RAIL_LENGTH / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.pocket(rail, s3d.circle(OR_GROOVE_RADIUS * 2), depth=OR_GROOVE_DEPTH + pocket_extra_depth, on=side)

hole_frames = s3d.grid(1, 5, 0, HOLE_SPACING, on=s3d.Frame((0, 0, HOLE_OFFSET + 2 * HOLE_SPACING), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.hole(rail, THREAD_HOLE_DIAMETER, on=hole_frames, csk=(THREAD_HOLE_DIAMETER + CHAMFER_DISTANCE, 90))