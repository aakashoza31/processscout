import sand3d as s3d

ELBOW_RADIUS = 30.0
OUTER_MAJOR = 20.0
OUTER_MINOR = 12.0
WALL_THICKNESS = 2.0
CLEARANCE_HOLE_DIAMETER = 5.0
CHAMFER_SIZE = 0.5

PATH = s3d.arc(center=(-3.1, -3.1), r=ELBOW_RADIUS / 2 ** 0.5, start=-45, end=-225)
PATH = s3d.transform(PATH, x=7.92, y=7.92, z=6)
OUTER = s3d.sweep("PipeElbow", s3d.ellipse(OUTER_MAJOR, OUTER_MINOR), PATH, frenet=True)
ELBOW = s3d.shell(OUTER, WALL_THICKNESS, open="start end")