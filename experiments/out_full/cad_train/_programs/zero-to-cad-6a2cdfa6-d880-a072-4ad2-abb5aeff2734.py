import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS = 30.0
HEIGHT = 30.0
WALL_THICKNESS = OUTER_RADIUS - INNER_RADIUS
RIB_HEIGHT = 5.0
RIB_WIDTH = 4.0
RIB_COUNT = 6
PAD_RADIUS = 8.0
PAD_RADIAL_THICKNESS = 5.0
PAD_OVERLAP = 1.0
MOUNT_HOLE_DIA = 3.0
CHAMFER_DIST = 0.5
SPLIT_GAP_WIDTH = 0.5
SPLIT_BRIDGE_HEIGHT = 4.0

shell = s3d.tube("Shell", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, HEIGHT)
ribs = s3d.at(s3d.box("Rib", RIB_HEIGHT, RIB_WIDTH, HEIGHT), on=s3d.ring(RIB_COUNT, OUTER_RADIUS))
shell = s3d.join(shell, ribs)
pad_center_radius = OUTER_RADIUS + PAD_RADIAL_THICKNESS / 2 - PAD_OVERLAP
pads = s3d.at(s3d.box("Pad", PAD_RADIAL_THICKNESS, 2 * PAD_RADIUS, HEIGHT), on=s3d.ring(2, pad_center_radius, start=30, angle=-60))
shell = s3d.join(shell, pads)
s3d.chamfer(shell, CHAMFER_DIST, edges="side")
s3d.hole(shell, MOUNT_HOLE_DIA, depth=HEIGHT + 1, on=s3d.ring(2, pad_center_radius, start=30, angle=-60))
groove = s3d.at(s3d.box("Split groove", SPLIT_GAP_WIDTH, 2 * OUTER_RADIUS + 2 * PAD_RADIUS, HEIGHT - SPLIT_BRIDGE_HEIGHT), z=SPLIT_BRIDGE_HEIGHT / 2)
s3d.cut(shell, groove)