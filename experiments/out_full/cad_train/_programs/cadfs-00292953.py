import sand3d as s3d
OUTER_SIDE = 500
WALL_THICKNESS = 20
INNER_SIDE = OUTER_SIDE - 2 * WALL_THICKNESS
HEIGHT = 500
NOTCH_RADIUS = 50
NOTCH_CENTER_HEIGHT = 250
NOTCH_CENTER_OFFSET = 0

part = s3d.extrude("SquareTube", s3d.rect(OUTER_SIDE, OUTER_SIDE), HEIGHT)
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(INNER_SIDE, INNER_SIDE), HEIGHT + 2 * WALL_THICKNESS), z=-WALL_THICKNESS)
part = s3d.cut(part, cavity)
s3d.hole(part, 2 * NOTCH_RADIUS, depth=WALL_THICKNESS, on=s3d.Frame((OUTER_SIDE / 2, NOTCH_CENTER_OFFSET, NOTCH_CENTER_HEIGHT), normal=(1, 0, 0), up=(0, 0, 1)))