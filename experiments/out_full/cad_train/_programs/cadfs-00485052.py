import sand3d as s3d

WIDTH = 1464
DEPTH = 1114
HEIGHT = 1871
WALL_THICKNESS = 1

outer = s3d.box("ShelledSolid", WIDTH, DEPTH, HEIGHT)
cavity = s3d.at(
    s3d.box("ShellOpening", WIDTH - 2 * WALL_THICKNESS, DEPTH - WALL_THICKNESS, HEIGHT),
    y=-WALL_THICKNESS / 2,
    z=WALL_THICKNESS,
)
s3d.cut(outer, cavity)