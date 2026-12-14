import sand3d as s3d
OUTER_LEFT = -62.16
OUTER_RIGHT = 72.4
OUTER_BOTTOM = -72.04
OUTER_TOP = 76.9
OUTER_RADIUS = 40.64
INNER_LEFT = -46.92
INNER_RIGHT = 57.16
INNER_BOTTOM = -56.8
INNER_TOP = 61.66
INNER_RADIUS = 25.4
EXTRUSION_DEPTH = 254.0
EXTRUSION_OFFSET = 25.4
RIM_RADIUS = 5.08
outer = s3d.extrude("Rounded hollow extrusion", s3d.rect(OUTER_TOP - OUTER_BOTTOM, OUTER_RIGHT - OUTER_LEFT, r=OUTER_RADIUS), EXTRUSION_DEPTH, both=True)
inner = s3d.extrude("inner tool", s3d.rect(INNER_TOP - INNER_BOTTOM, INNER_RIGHT - INNER_LEFT, r=INNER_RADIUS), EXTRUSION_DEPTH + 2 * RIM_RADIUS, both=True)
outer = s3d.transform(outer, y=0, z=(OUTER_BOTTOM + OUTER_TOP) / 2, ry=90)
inner = s3d.transform(inner, y=0, z=(INNER_BOTTOM + INNER_TOP) / 2, ry=90)
outer = s3d.cut(outer, inner)
outer = s3d.chamfer(outer, RIM_RADIUS, edges="top bottom")