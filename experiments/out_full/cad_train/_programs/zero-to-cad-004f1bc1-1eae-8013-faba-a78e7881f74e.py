import sand3d as s3d

OUTER_RADIUS = 30
HEIGHT = 20
WALL_THICKNESS = 2
INNER_RADIUS = 12
GAP = 2
HOLE_DIAMETER = 10
FILLET_HEIGHT = 0.5

outer = s3d.cylinder("outer", OUTER_RADIUS * 2, HEIGHT)
inner_gap = s3d.cylinder("inner gap", (INNER_RADIUS + GAP) * 2, HEIGHT)
s3d.cut(outer, inner_gap)
inner_solid = s3d.cylinder("inner solid", INNER_RADIUS * 2, HEIGHT)
inner_cavity = s3d.cylinder("inner cavity", (INNER_RADIUS - WALL_THICKNESS) * 2, HEIGHT - WALL_THICKNESS)
s3d.at(inner_cavity, z=WALL_THICKNESS)
s3d.cut(inner_solid, inner_cavity)
s3d.join(outer, inner_solid)
cap = s3d.cylinder("top cap", OUTER_RADIUS * 2, FILLET_HEIGHT)
s3d.at(cap, z=HEIGHT - FILLET_HEIGHT)
s3d.join(outer, cap)
s3d.hole(outer, HOLE_DIAMETER)
