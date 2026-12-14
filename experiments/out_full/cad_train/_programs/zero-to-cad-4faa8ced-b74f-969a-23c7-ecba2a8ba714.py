import sand3d as s3d

OUTER_RADIUS = 45
INNER_HOLE_RADIUS = 10
THICKNESS = 8
HUB_RADIUS = 12
GROOVE_WIDTH = 2
GROOVE_DEPTH = 1
BLADE_COUNT = 6
BLADE_WIDTH = 6
CHAMFER_DISTANCE = 0.5

hub = s3d.cylinder("hub", HUB_RADIUS * 2, THICKNESS)
blade = s3d.extrude("blade", s3d.poly([(0, 0), (OUTER_RADIUS, -BLADE_WIDTH / 2), (OUTER_RADIUS, BLADE_WIDTH / 2)]), THICKNESS)
blades = s3d.at(blade, on=s3d.ring(BLADE_COUNT, 0, angle=360))
result = s3d.join(hub, blades)
s3d.hole(result, INNER_HOLE_RADIUS * 2)
groove = s3d.tube("groove", (OUTER_RADIUS - GROOVE_WIDTH / 2) * 2, (OUTER_RADIUS - GROOVE_WIDTH / 2) * 2 - GROOVE_WIDTH, GROOVE_DEPTH + THICKNESS / 1000)
groove = s3d.at(groove, z=THICKNESS - GROOVE_DEPTH)
s3d.cut(result, groove)
s3d.chamfer(result, CHAMFER_DISTANCE, edges="side")