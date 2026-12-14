import sand3d as s3d

LENGTH = 457.2
OUTER_RADIUS = 3.4925
INNER_RADIUS = 3.175
EXTRUSION_DEPTH = 6.35

outer = s3d.slot(LENGTH + 2 * OUTER_RADIUS, 2 * OUTER_RADIUS)
inner = s3d.slot(LENGTH + 2 * INNER_RADIUS, 2 * INNER_RADIUS)
outer_solid = s3d.extrude("outer extrusion", outer, EXTRUSION_DEPTH, both=True)
inner_tool = s3d.extrude("inner extrusion", inner, EXTRUSION_DEPTH, both=True)
ring = s3d.cut(outer_solid, inner_tool)
s3d.at(ring, x=0, z=EXTRUSION_DEPTH / 2)