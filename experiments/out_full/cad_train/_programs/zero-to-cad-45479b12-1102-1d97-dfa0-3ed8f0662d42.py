import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 40.0
HOUSING_HEIGHT = 30.0
WALL_THICKNESS = 4.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 12.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 20.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
FILLET_RADIUS = 1.5
CHAMFER_DISTANCE = 1.0

INNER_LENGTH = OUTER_LENGTH - 2 * WALL_THICKNESS
INNER_WIDTH = OUTER_WIDTH - 2 * WALL_THICKNESS
CUTTER_EXTRA_DEPTH = WALL_THICKNESS
CUTTER_HEIGHT = HOUSING_HEIGHT + CUTTER_EXTRA_DEPTH
RIB_PROJECTION = WALL_THICKNESS
RIB_OVERLAP = RIB_PROJECTION / 1000

housing = s3d.box("housing", OUTER_LENGTH, OUTER_WIDTH, HOUSING_HEIGHT)
cavity = s3d.at(s3d.box("cavity", INNER_LENGTH, INNER_WIDTH, CUTTER_HEIGHT), z=WALL_THICKNESS)
s3d.cut(housing, cavity)

side_rib = s3d.at(s3d.box("side rib", RIB_WIDTH, RIB_PROJECTION, RIB_HEIGHT), z=(HOUSING_HEIGHT - RIB_HEIGHT) / 2)
side_copies = [s3d.at(s3d.copy(side_rib), y=side * (OUTER_WIDTH / 2 + RIB_PROJECTION / 2 - RIB_OVERLAP)) for side in (-1, 1)]
s3d.delete(side_rib)
s3d.join(housing, side_copies)
end_rib = s3d.at(s3d.box("end rib", RIB_PROJECTION, RIB_HEIGHT, RIB_WIDTH), z=(HOUSING_HEIGHT - RIB_WIDTH) / 2)
end_copies = [s3d.at(s3d.copy(end_rib), x=side * (OUTER_LENGTH / 2 + RIB_PROJECTION / 2 - RIB_OVERLAP)) for side in (-1, 1)]
s3d.delete(end_rib)
s3d.join(housing, end_copies)
s3d.soften(housing, min(FILLET_RADIUS, CHAMFER_DISTANCE), angle=20)