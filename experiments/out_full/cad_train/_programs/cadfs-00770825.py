import sand3d as s3d

INNER_RADIUS = 1.75
OUTER_RADIUS = 3.75
UPPER_CENTER_Y = 18.25
LOWER_CENTER_Y = -18.25
EXTRUSION_DEPTH = 15

outer = s3d.poly([
    s3d.arc(center=(0, UPPER_CENTER_Y), r=OUTER_RADIUS, start=0, end=180),
    (-OUTER_RADIUS, LOWER_CENTER_Y),
    s3d.arc(center=(0, LOWER_CENTER_Y), r=OUTER_RADIUS, start=180, end=360),
])
inner = s3d.poly([
    s3d.arc(center=(0, UPPER_CENTER_Y), r=INNER_RADIUS, start=0, end=180),
    (-INNER_RADIUS, LOWER_CENTER_Y),
    s3d.arc(center=(0, LOWER_CENTER_Y), r=INNER_RADIUS, start=180, end=360),
])
outer_solid = s3d.extrude("outer", outer, EXTRUSION_DEPTH)
inner_tool = s3d.extrude("inner", inner, EXTRUSION_DEPTH)
ring = s3d.cut(outer_solid, inner_tool)