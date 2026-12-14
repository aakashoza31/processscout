import sand3d as s3d

FRONT_OUTER_SIDE = 237.0
FRONT_INNER_SIDE = 227.0
TRANSITION_SIDE = 164.0
FRONT_DEPTH = 20.0
REAR_DEPTH = 16.0
WALL_THICKNESS = 1.0
HOLE_RADIUS = 4.5
HOLE_SPACING = 25.0
HOLE_X = 28.0

outer = s3d.loft("outer shell",
    s3d.at(s3d.rect(FRONT_OUTER_SIDE, FRONT_OUTER_SIDE), z=FRONT_DEPTH + REAR_DEPTH),
    s3d.at(s3d.rect(TRANSITION_SIDE, TRANSITION_SIDE), z=REAR_DEPTH),
    s3d.at(s3d.rect(TRANSITION_SIDE, TRANSITION_SIDE), z=0))
inner_transition = TRANSITION_SIDE - 2 * WALL_THICKNESS
inner = s3d.loft("inner void",
    s3d.at(s3d.rect(FRONT_INNER_SIDE, FRONT_INNER_SIDE), z=FRONT_DEPTH + REAR_DEPTH),
    s3d.at(s3d.rect(inner_transition, inner_transition), z=REAR_DEPTH),
    s3d.at(s3d.rect(inner_transition, inner_transition), z=0))
s3d.cut(outer, inner)
hole_height = REAR_DEPTH / 2
hole_frames = [
    s3d.Frame((0, -HOLE_SPACING, hole_height), normal=(1, 0, 0)),
    s3d.Frame((0, HOLE_SPACING, hole_height), normal=(1, 0, 0)),
]
s3d.hole(outer, 2 * HOLE_RADIUS, on=hole_frames, depth=FRONT_OUTER_SIDE + TRANSITION_SIDE)
