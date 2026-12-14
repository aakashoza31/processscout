import sand3d as s3d

PLATE_WIDTH = 75.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 15.0
SKETCH_OFFSET = 25.0
MOUNT_HOLE_RADIUS = 5.0
POST_RADIUS = 5.0
PIN_RADIUS = 2.0
POST_DEPTH = 50.0
PIN_DEPTH = 53.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.hole(plate, 2 * MOUNT_HOLE_RADIUS, on=[s3d.Frame((-27.5, 20.0, 0)), s3d.Frame((27.5, -20.0, 0))])
post_frames = [s3d.Frame((0.0, 19.35, 0)), s3d.Frame((20.05, -6.2, 0)), s3d.Frame((-24.0, -19.25, 0))]
posts = s3d.at(s3d.cylinder("Post", 2 * POST_RADIUS, POST_DEPTH), on=post_frames)
pins = s3d.at(s3d.cylinder("Pin", 2 * PIN_RADIUS, PIN_DEPTH), on=post_frames)
s3d.join(plate, posts, pins)