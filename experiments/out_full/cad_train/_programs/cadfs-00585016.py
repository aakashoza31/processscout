import sand3d as s3d

OUTER_WIDTH = 101.6
OUTER_HEIGHT = 304.8
INNER_WIDTH = 92.075
INNER_HEIGHT = 295.275
EXTRUSION_DEPTH = 1819.275
EXTRUSION_OFFSET = 25.4
FILLET_RADIUS = 9.525

outer = s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=FILLET_RADIUS)
inner = s3d.rect(INNER_WIDTH, INNER_HEIGHT, r=FILLET_RADIUS)
outer_solid = s3d.extrude("outer", outer, EXTRUSION_DEPTH)
inner_tool = s3d.at(s3d.extrude("inner", inner, EXTRUSION_DEPTH), z=0)
tube = s3d.cut(outer_solid, inner_tool)
s3d.at(tube, z=EXTRUSION_OFFSET)