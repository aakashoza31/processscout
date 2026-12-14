import sand3d as s3d

LEFT_X = -6.35
LEFT_Y = 0.0
ARC_MID_X = -0.104
ARC_MID_Y = -4.33
RIGHT_X = 6.14
INNER_RIGHT_X = 1.58
INNER_LEFT_X = -1.76
EXTRUSION_DEPTH = 12.7
HOLE_DIAMETER = 6.63
HOLE_DEPTH = 2.54

X_SHIFT = -ARC_MID_X
Y_SHIFT = -ARC_MID_Y / 2
ARC_CENTER_Y = ((RIGHT_X - ARC_MID_X) ** 2 - ARC_MID_Y ** 2) / (-2 * ARC_MID_Y)
ARC_RADIUS = ((RIGHT_X - ARC_MID_X) ** 2 + ARC_CENTER_Y ** 2) ** 0.5

outline = s3d.poly([
    (LEFT_X + X_SHIFT, LEFT_Y + Y_SHIFT),
    s3d.arc(center=(0, ARC_CENTER_Y + Y_SHIFT), r=ARC_RADIUS, start=200.5, end=339.5),
    (INNER_RIGHT_X + X_SHIFT, Y_SHIFT),
    (INNER_LEFT_X + X_SHIFT, Y_SHIFT),
])
part = s3d.extrude("ParametricSolid", outline, EXTRUSION_DEPTH)
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=part.face("top").move(y=-6.32 + Y_SHIFT))