import sand3d as s3d

OUTER_RADIUS = 10.25
INNER_RADIUS = 9.45
EXTRUSION_DEPTH = 100.0
CENTER_X = -0.927
CENTER_Y = 0.0
LIP_DEPTH = 2.0

# Symmetric lip endpoints at the 145° and 215° ends of the C arc.
LIP_ENDS = [
    (CENTER_X - 6.758, CENTER_Y + 4.727),
    (CENTER_X - 6.758, CENTER_Y - 4.727),
]
section = s3d.poly([
    s3d.arc(center=(CENTER_X, CENTER_Y), r=OUTER_RADIUS, start=215.0, end=505.0),
    LIP_ENDS[0],
    s3d.arc(center=(CENTER_X, CENTER_Y), r=INNER_RADIUS, start=145.0, end=-145.0),
    LIP_ENDS[1],
])
s3d.extrude("C_section", section, EXTRUSION_DEPTH)