import sand3d as s3d

OUTER_RADIUS = 30.0
OUTER_HEIGHT = 40.0
OUTER_WALL_THICKNESS = 5.0
GAP_THICKNESS = 5.0
INNER_WALL_THICKNESS = 4.0
SET_SCREW_DIAMETER = 4.0
SET_SCREW_DEPTH = 15.0
SET_SCREW_OFFSET = 20.0
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 4.0
RIB_OVERLAP = 1.0

inner_layer_outer_radius = OUTER_RADIUS - OUTER_WALL_THICKNESS - GAP_THICKNESS
rib_length = GAP_THICKNESS + 2 * RIB_OVERLAP
outer_shell = s3d.tube("OuterShell", 2 * OUTER_RADIUS, 2 * (OUTER_RADIUS - OUTER_WALL_THICKNESS), OUTER_HEIGHT)
inner_layer = s3d.cylinder("InnerLayer", 2 * inner_layer_outer_radius, OUTER_HEIGHT)
s3d.join(outer_shell, inner_layer)
rib = s3d.box("ConnectingRib", rib_length, RIB_WIDTH, OUTER_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(3, inner_layer_outer_radius + GAP_THICKNESS / 2))
s3d.join(outer_shell, ribs)
s3d.chamfer(outer_shell, CHAMFER_DISTANCE, angle=80.0)
s3d.hole(outer_shell, SET_SCREW_DIAMETER, depth=SET_SCREW_DEPTH, on=s3d.Frame((SET_SCREW_OFFSET, 0, OUTER_HEIGHT)))