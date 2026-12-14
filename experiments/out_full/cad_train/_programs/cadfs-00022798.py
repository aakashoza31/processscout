import sand3d as s3d

OUTER_RADIUS = 15.0
FLOOR_RADIUS = 12.54
CENTRAL_BOSS_RADIUS = 2.43
CENTRAL_BORE_RADIUS = 1.02
BOLT_HOLE_RADIUS = 1.25
BOLT_CIRCLE_RADIUS = 6.27
OUTER_DEPTH = 5.0
FLOOR_DEPTH = 3.0
BOSS_DEPTH = 5.0

part = s3d.cylinder("part", OUTER_RADIUS * 2, OUTER_DEPTH)
# The top recess is two units deep, leaving a three-unit floor.
pocket_tool = s3d.cylinder("pocket", FLOOR_RADIUS * 2, OUTER_DEPTH - FLOOR_DEPTH + 2)
pocket_tool = s3d.at(pocket_tool, z=FLOOR_DEPTH)
part = s3d.cut(part, pocket_tool)
boss = s3d.cylinder("boss", CENTRAL_BOSS_RADIUS * 2, BOSS_DEPTH)
part = s3d.join(part, boss)
s3d.hole(part, CENTRAL_BORE_RADIUS * 2)
s3d.hole(part, BOLT_HOLE_RADIUS * 2, on=s3d.ring(4, BOLT_CIRCLE_RADIUS))