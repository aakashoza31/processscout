import sand3d as s3d

LEFT_CENTER_X = -134.45
RIGHT_CENTER_X = 1389.55
CENTER_Y = 46.94
OUTER_RADIUS = 33.02
INNER_RADIUS = 30.48
THICKNESS = 7.112
TOP_HOLE_X = 28.11
TOP_HOLE_Y = 79.96 - 3.556
TOP_HOLE_RADIUS = 1.08
SIDE_HOLE_RADIUS = 1.27

MID_X = (LEFT_CENTER_X + RIGHT_CENTER_X) / 2

def capsule(radius):
    return s3d.poly([
        (LEFT_CENTER_X - MID_X, CENTER_Y - CENTER_Y - radius),
        (RIGHT_CENTER_X - MID_X, -radius),
        s3d.arc(center=(RIGHT_CENTER_X - MID_X, 0), r=radius, start=-90, end=90),
        (LEFT_CENTER_X - MID_X, radius),
        s3d.arc(center=(LEFT_CENTER_X - MID_X, 0), r=radius, start=90, end=270),
    ])

rail = s3d.extrude("capsule rail", capsule(OUTER_RADIUS), THICKNESS)
inner = s3d.extrude("inner opening", capsule(INNER_RADIUS), THICKNESS + 2)
inner = s3d.at(inner, z=-1)
s3d.cut(rail, inner)
s3d.hole(rail, 2 * TOP_HOLE_RADIUS, on=(TOP_HOLE_X - MID_X, TOP_HOLE_Y - CENTER_Y))
side_tool = s3d.at(s3d.cylinder("side hole tool", 2 * SIDE_HOLE_RADIUS, 2 * OUTER_RADIUS + 2), x=LEFT_CENTER_X - MID_X, y=0, z=THICKNESS / 2, rx=90)
s3d.cut(rail, side_tool)