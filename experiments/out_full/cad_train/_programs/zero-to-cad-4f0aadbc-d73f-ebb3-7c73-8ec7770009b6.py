import sand3d as s3d

ROD_RADIUS = 20.0
ROD_LENGTH = 80.0
FILLET_RADIUS = 2.0
HOLE_SIZE = 5.0
WALL_THICKNESS = 4.0
HELIX_PITCH = 20.0
HELIX_TURNS = 3.0
HELIX_STEPS_PER_TURN = 30

rod = s3d.cylinder("Rod", 2 * ROD_RADIUS, ROD_LENGTH)
s3d.fillet(rod, FILLET_RADIUS, edges="top bottom")
path = s3d.helix(2 * (ROD_RADIUS - WALL_THICKNESS - HOLE_SIZE / 2), HELIX_PITCH, HELIX_TURNS * HELIX_PITCH)
cutter = s3d.sweep("Helical square cutter", s3d.rect(HOLE_SIZE, HOLE_SIZE), path)
s3d.cut(rod, cutter)