import sand3d as s3d
CORE_RADIUS = 20.0
CORE_HEIGHT = 60.0
FIN_LENGTH = 8.0
FIN_OUTER_RADIUS = CORE_RADIUS + FIN_LENGTH
CUTTER_EXTRA_DEPTH = CORE_HEIGHT * 0.001

core = s3d.cylinder("Core", CORE_RADIUS * 2, CORE_HEIGHT)
shell = s3d.extrude("Outer shell", s3d.circle(FIN_OUTER_RADIUS * 2), CORE_HEIGHT)
s3d.hole(shell, CORE_RADIUS * 2, depth=CORE_HEIGHT + 2 * CUTTER_EXTRA_DEPTH)
s3d.transform(shell, z=CORE_HEIGHT / 2)
s3d.join(core, shell)
