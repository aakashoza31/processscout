import sand3d as s3d

OUTER_DIAMETER = 80.0
HEIGHT = 30.0
WALL_THICKNESS = 4.0
RIB_COUNT = 6
RIB_THICKNESS = 3.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 22.0
COUNTERBORE_DIAMETER = 20.0
COUNTERBORE_DEPTH = 5.0
THROUGH_HOLE_DIAMETER = 8.0
FILLET_RADIUS = 2.0

housing = s3d.cylinder("Housing", OUTER_DIAMETER, HEIGHT)
cavity = s3d.at(s3d.cylinder("Interior cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(housing, cavity)
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_THICKNESS, RIB_WIDTH), RIB_HEIGHT), z=WALL_THICKNESS, on=s3d.ring(RIB_COUNT, 0))
s3d.join(housing, ribs)
s3d.hole(housing, THROUGH_HOLE_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
s3d.soften(housing, FILLET_RADIUS, angle=30)
