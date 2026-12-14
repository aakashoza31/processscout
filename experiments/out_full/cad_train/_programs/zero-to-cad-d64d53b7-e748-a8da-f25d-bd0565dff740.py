import sand3d as s3d

KNOB_DIAMETER = 40.0
KNOB_HEIGHT = 15.0
WALL_THICKNESS = 2.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 3.0
BLIND_HOLE_DIAMETER = 10.0
BLIND_HOLE_DEPTH = 8.0
CHAMFER_SIZE = 0.5

outer_radius = KNOB_DIAMETER / 2
rib_outer_radius = outer_radius + RIB_WIDTH
rib_bottom = KNOB_HEIGHT - RIB_HEIGHT
hole_radius = BLIND_HOLE_DIAMETER / 2
hole_bottom = KNOB_HEIGHT - BLIND_HOLE_DEPTH
chamfer_level = KNOB_HEIGHT - CHAMFER_SIZE

knob = s3d.revolve("Knob", [
    (WALL_THICKNESS, 0),
    (WALL_THICKNESS, hole_bottom),
    (hole_radius, hole_bottom),
    (hole_radius, rib_bottom),
    (outer_radius, rib_bottom),
    (outer_radius + CHAMFER_SIZE, chamfer_level),
    (rib_outer_radius - CHAMFER_SIZE, KNOB_HEIGHT),
    (outer_radius + CHAMFER_SIZE, KNOB_HEIGHT),
    (outer_radius, chamfer_level),
    (outer_radius, 0),
])