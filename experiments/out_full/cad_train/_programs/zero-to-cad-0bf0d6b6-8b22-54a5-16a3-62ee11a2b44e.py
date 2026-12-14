import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 8.0
HEIGHT = 20.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 4.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 12.0
HOLE_DIAMETER = 5.0
HOLE_CENTER_OFFSET = OUTER_DIAMETER / 2.0 - WALL_THICKNESS / 2.0
CHAMFER_DISTANCE = 0.8

inner_diameter = OUTER_DIAMETER - 2 * WALL_THICKNESS
inner_radius = inner_diameter / 2
outer_radius = OUTER_DIAMETER / 2
body = s3d.cylinder("Spacer", OUTER_DIAMETER, HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity cutter", inner_diameter, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
groove_x = inner_radius - GROOVE_DEPTH
cutter = s3d.at(s3d.box("Groove cutter", GROOVE_DEPTH * 2, GROOVE_WIDTH, HEIGHT + 2 * WALL_THICKNESS), x=groove_x, z=-WALL_THICKNESS)
s3d.cut(body, cutter)
rib_x_min = outer_radius - RIB_HEIGHT / 2 - RIB_HEIGHT
rib_x_max = outer_radius - RIB_HEIGHT / 2 + RIB_HEIGHT
rib = s3d.extrude("Rib", s3d.poly([(rib_x_min + CHAMFER_DISTANCE, -RIB_WIDTH / 2), (rib_x_max - CHAMFER_DISTANCE, -RIB_WIDTH / 2), (rib_x_max, -RIB_WIDTH / 2 + CHAMFER_DISTANCE), (rib_x_max, RIB_WIDTH / 2 - CHAMFER_DISTANCE), (rib_x_max - CHAMFER_DISTANCE, RIB_WIDTH / 2), (rib_x_min + CHAMFER_DISTANCE, RIB_WIDTH / 2), (rib_x_min, RIB_WIDTH / 2 - CHAMFER_DISTANCE), (rib_x_min, -RIB_WIDTH / 2 + CHAMFER_DISTANCE)]), HEIGHT)
s3d.join(body, rib)
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(3, HOLE_CENTER_OFFSET))