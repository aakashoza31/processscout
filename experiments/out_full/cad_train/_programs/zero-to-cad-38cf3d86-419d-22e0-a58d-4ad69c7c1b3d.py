import sand3d as s3d

ELBOW_CENTER = 23.0
PIPE_INNER_RADIUS = 5.0
PIPE_WALL_THICKNESS = 2.0
PIPE_OUTER_RADIUS = PIPE_INNER_RADIUS + PIPE_WALL_THICKNESS
SWEEP_ANGLE = 130.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 20.0
CHAMFER_SIZE = 0.5

path = s3d.arc(center=(0, 0), r=ELBOW_CENTER, start=0, end=SWEEP_ANGLE)
elbow = s3d.sweep("Elbow", s3d.circle(2 * PIPE_OUTER_RADIUS), path)
bore_path = s3d.arc(center=(0, 0), r=ELBOW_CENTER, start=-3, end=SWEEP_ANGLE + 3)
bore = s3d.sweep("Bore", s3d.circle(2 * PIPE_INNER_RADIUS), bore_path)
s3d.cut(elbow, bore)
s3d.hole(elbow, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.Frame((ELBOW_CENTER * 0.423, ELBOW_CENTER * 0.906, 0), normal=(0.423, 0.906, 0)))
s3d.chamfer(elbow, CHAMFER_SIZE, angle=1)
