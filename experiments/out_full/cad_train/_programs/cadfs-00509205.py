import sand3d as s3d

ROD_RADIUS = 9.5
ROD_LENGTH = 630
HOLE_RADIUS = 6.5
HOLE_DEPTH_EACH_SIDE = 25

rod = s3d.cylinder("Rod", 2 * ROD_RADIUS, ROD_LENGTH)
hole_frames = [s3d.Frame((0, 0, 620), (1, 0, 0)), s3d.Frame((0, 0, 520), (1, 0, 0)), s3d.Frame((0, 0, 60), (1, 0, 0))]
s3d.hole(rod, 2 * HOLE_RADIUS, depth=2 * HOLE_DEPTH_EACH_SIDE, on=hole_frames)