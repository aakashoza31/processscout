import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 60.0
THICKNESS = 15.0
RIB_HEIGHT = 5.0
RIB_THICKNESS = 2.0
CENTRAL_HOLE_DIAMETER = 10.0
BLIND_DEPTH = 8.0
OUTER_FILLET = 2.0
NOTCH_WIDTH = 6.0
NOTCH_DEPTH = 3.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
ring = s3d.revolve("Ring", [
    (outer_radius, THICKNESS - OUTER_FILLET),
    (outer_radius - OUTER_FILLET, THICKNESS),
    (inner_radius + RIB_THICKNESS + OUTER_FILLET, THICKNESS),
    (inner_radius + RIB_THICKNESS, THICKNESS - OUTER_FILLET),
    (inner_radius + RIB_THICKNESS, THICKNESS - RIB_HEIGHT),
    (inner_radius, THICKNESS - RIB_HEIGHT),
    (inner_radius, OUTER_FILLET),
    (inner_radius + OUTER_FILLET, 0),
    (outer_radius - OUTER_FILLET, 0),
    (outer_radius, OUTER_FILLET),
])
tool = s3d.box("Notch", NOTCH_DEPTH, NOTCH_WIDTH, THICKNESS + 2 * OUTER_FILLET)
tool = s3d.at(tool, x=outer_radius - NOTCH_DEPTH / 2, z=-OUTER_FILLET)
s3d.cut(ring, tool)