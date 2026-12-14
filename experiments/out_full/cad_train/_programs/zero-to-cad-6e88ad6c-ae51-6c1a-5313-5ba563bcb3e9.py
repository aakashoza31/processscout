import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 12.0
SHELL_THICKNESS = 2.0
BOLT_HOLE_DIAMETER = 8.0
OUTER_FILLET_RADIUS = 0.5
POCKET_WIDTH = 6.0
POCKET_DEPTH = 3.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - SHELL_THICKNESS
hole_radius = BOLT_HOLE_DIAMETER / 2
fillet = OUTER_FILLET_RADIUS

cup = s3d.revolve("Cup", [
    (hole_radius + fillet, 0),
    (hole_radius, fillet),
    (hole_radius, SHELL_THICKNESS - fillet),
    (hole_radius + fillet, SHELL_THICKNESS),
    (inner_radius - fillet, SHELL_THICKNESS),
    (inner_radius, SHELL_THICKNESS + fillet),
    (inner_radius, PLATE_THICKNESS - fillet),
    (inner_radius + fillet, PLATE_THICKNESS),
    (outer_radius - fillet, PLATE_THICKNESS),
    (outer_radius, PLATE_THICKNESS - fillet),
    (outer_radius, fillet),
    (outer_radius - fillet, 0),
])