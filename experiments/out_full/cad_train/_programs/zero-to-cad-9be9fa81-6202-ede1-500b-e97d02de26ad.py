import sand3d as s3d
MAX_DIMENSION = 100.0
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
RING_WIDTH = 20.0
RIB_HEIGHT = 10.0
RIB_WIDTH = 5.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 5.0
HOLE_EDGE_OFFSET = 8.0
CENTRAL_HOLE_DIAMETER = 8.0
POCKET_DIAMETER = 15.0
POCKET_DEPTH = 4.0
body = s3d.extrude("Hexagonal spacer", s3d.polygon(6, OUTER_DIAMETER), RING_WIDTH)
s3d.chamfer(body, CHAMFER_SIZE, edges="side")
s3d.hole(body, INNER_DIAMETER, depth=RING_WIDTH)
rib_outer_diameter = INNER_DIAMETER + 2 * RIB_HEIGHT
rib = s3d.cylinder("Revolved internal rib", rib_outer_diameter, RIB_WIDTH)
rib = s3d.at(rib, z=-RIB_WIDTH / 2)
s3d.join(body, rib)
hole_circle_radius = OUTER_DIAMETER / 2 - HOLE_EDGE_OFFSET
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(6, hole_circle_radius), depth=RING_WIDTH)