import sand3d as s3d

HALF_WIDTH = 137.5
BOTTOM_Y = 275.0
TOP_Y = 617.0
CORNER_RADIUS = 20.0
SIDE_END_Y = 597.01
TOP_HALF_WIDTH = 116.91
THICKNESS = 20.0
Z_OFFSET = 25.0

# The measured outline is symmetric; splines replace the sampled cubic corner runs.
outline = s3d.poly([
    (-HALF_WIDTH, BOTTOM_Y),
    (HALF_WIDTH, BOTTOM_Y),
    (HALF_WIDTH, SIDE_END_Y),
    s3d.tangent_arc((TOP_HALF_WIDTH, TOP_Y)),
    (-TOP_HALF_WIDTH, TOP_Y),
    s3d.tangent_arc((-HALF_WIDTH, SIDE_END_Y)),
])
plate = s3d.extrude("Plate", outline, THICKNESS)
s3d.at(plate, y=-(BOTTOM_Y + TOP_Y) / 2)