import sand3d as s3d

BODY_RADIUS = 44.45
BODY_LENGTH = 88.9
BODY_OFFSET = 25.4
SHOULDER_RADIUS = 41.275
SHOULDER_LENGTH = 25.4
SHOULDER_START = 25.4
END_HOLE_RADIUS = 6.35
END_HOLE_DEPTH = 25.4
GROOVE_OUTER_RADIUS = 44.45
GROOVE_INNER_RADIUS = 41.91
GROOVE_DEPTH = 0.127
RADIAL_HOLE_RADIUS = 6.35
RADIAL_HOLE_CENTER = 76.2

body = s3d.cylinder("Body", 2 * BODY_RADIUS, BODY_LENGTH)
s3d.hole(body, 2 * END_HOLE_RADIUS, on=s3d.Frame((0, 0, BODY_LENGTH), normal=(0, 0, -1)), depth=END_HOLE_DEPTH)
relief_tool = s3d.cylinder("Shoulder relief tool", 2 * (BODY_RADIUS + 1), SHOULDER_LENGTH)
relief_core = s3d.cylinder("Shoulder core", 2 * SHOULDER_RADIUS, SHOULDER_LENGTH + 0.02)
relief = s3d.cut(relief_tool, s3d.at(relief_core, z=-0.01))
relief = s3d.at(relief, z=SHOULDER_START)
s3d.cut(body, relief)
groove_tool = s3d.cylinder("Groove tool", 2 * GROOVE_OUTER_RADIUS, GROOVE_DEPTH)
groove_core = s3d.cylinder("Groove core", 2 * GROOVE_INNER_RADIUS, GROOVE_DEPTH + 0.02)
groove = s3d.cut(groove_tool, s3d.at(groove_core, z=-0.01))
groove = s3d.at(groove, z=6.35)
s3d.cut(body, groove)
radial_length = BODY_RADIUS * 1.2
radial = s3d.cylinder("Radial bore tool", 2 * RADIAL_HOLE_RADIUS, radial_length)
radial = s3d.at(radial, y=BODY_RADIUS * 0.55 + radial_length / 2, z=BODY_LENGTH - RADIAL_HOLE_CENTER, rx=90)
s3d.cut(body, radial)