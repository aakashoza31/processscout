import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
THICKNESS = 10.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 2.0
FILLET_RADIUS = 0.8
TAB_WIDTH = 8.0
TAB_HEIGHT = 5.0
TAB_THICKNESS = 2.0
TAB_ANGLE = 45.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
profile = s3d.poly([
    (outer_radius - FILLET_RADIUS, 0),
    (inner_radius + FILLET_RADIUS, 0),
    s3d.tangent_arc((inner_radius, -FILLET_RADIUS)),
    (inner_radius, -THICKNESS - GROOVE_DEPTH),
    (inner_radius + GROOVE_WIDTH, -THICKNESS - GROOVE_DEPTH),
    (inner_radius + GROOVE_WIDTH, -THICKNESS),
    (outer_radius, -THICKNESS),
    (outer_radius, -FILLET_RADIUS),
    s3d.tangent_arc((outer_radius - FILLET_RADIUS, 0)),
])
gasket = s3d.revolve("Gasket", profile)
# Tab lies at the outer rim and is fused into the ring; its source rotation is zero.
tab = s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS)
tab = s3d.at(tab, x=outer_radius - TAB_WIDTH / 2, y=0, z=0)
s3d.join(gasket, tab)