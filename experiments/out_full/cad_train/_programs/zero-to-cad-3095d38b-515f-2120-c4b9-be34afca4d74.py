import sand3d as s3d

OUTER_RADIUS = 40.0
COVER_HEIGHT = 30.0
WALL_THICKNESS = 5.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
RIB_WIDTH = 8.0
RIB_HEIGHT = 15.0
RIB_THICKNESS = 2.0
RIB_COUNT = 6
CENTRAL_HOLE_DIAMETER = 12.0
EDGE_CHAMFER = 0.8

cover = s3d.cylinder("Cover", 2 * OUTER_RADIUS, COVER_HEIGHT)
cavity = s3d.at(s3d.cylinder("Interior cavity", 2 * INNER_RADIUS, COVER_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(cover, cavity)
rib_center_radius = INNER_RADIUS - RIB_THICKNESS / 2
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), z=COVER_HEIGHT / 2)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_center_radius))
s3d.join(cover, ribs)
s3d.hole(cover, CENTRAL_HOLE_DIAMETER)
