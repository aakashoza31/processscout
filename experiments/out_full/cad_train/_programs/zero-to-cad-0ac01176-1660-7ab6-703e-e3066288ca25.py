import sand3d as s3d
OUTER_RADIUS = 45.0
FLANGE_THICKNESS = 8.0
SHELL_THICKNESS = 1.5
POCKET_RADIUS = 12.0
POCKET_DEPTH = 4.0
HOLE_DIAMETER = 6.0
HOLE_RADIUS_FROM_CENTER = 22.0
HOLE_DEPTH = 6.0

part = s3d.cylinder("Part", 2 * OUTER_RADIUS, FLANGE_THICKNESS)
inner_radius = OUTER_RADIUS - SHELL_THICKNESS
cavity_height = FLANGE_THICKNESS - 2 * SHELL_THICKNESS
cavity = s3d.at(s3d.cylinder("Interior cavity", 2 * inner_radius, cavity_height), z=SHELL_THICKNESS)
part = s3d.cut(part, cavity)
pocket = s3d.at(s3d.cylinder("Central pocket", 2 * POCKET_RADIUS, POCKET_DEPTH), z=FLANGE_THICKNESS - POCKET_DEPTH)
part = s3d.cut(part, pocket)
holes = s3d.at(s3d.cylinder("Blind holes", HOLE_DIAMETER, HOLE_DEPTH), on=s3d.ring(3, HOLE_RADIUS_FROM_CENTER), z=FLANGE_THICKNESS - HOLE_DEPTH)
part = s3d.cut(part, holes)