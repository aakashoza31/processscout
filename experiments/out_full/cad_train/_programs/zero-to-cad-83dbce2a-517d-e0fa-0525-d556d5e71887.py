import sand3d as s3d
import math
PIPE_OUTER_D = 20.0
PIPE_THICKNESS = 2.0
ELBOW_ANGLE_DEG = 30.0
CENTER_RADIUS = 30.0
RIB_HEIGHT = 4.0
RIB_ANGLE_DEG = 10.0
SET_SCREW_HOLE_D = 3.0
COUNTERSINK_DIA = 6.0
COUNTERSINK_ANGLE_DEG = 82.0
CHAMFER_DIST = 0.5
INNER_RADIUS = CENTER_RADIUS - PIPE_OUTER_D / 2
OUTER_RADIUS = CENTER_RADIUS + PIPE_OUTER_D / 2
MID_ANGLE = ELBOW_ANGLE_DEG / 2
base = s3d.revolve("Elbow", s3d.poly([(INNER_RADIUS, 0), (OUTER_RADIUS, 0), s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=0, end=ELBOW_ANGLE_DEG), (INNER_RADIUS * math.cos(math.radians(ELBOW_ANGLE_DEG)), INNER_RADIUS * math.sin(math.radians(ELBOW_ANGLE_DEG))), s3d.arc(center=(0, 0), r=INNER_RADIUS, start=ELBOW_ANGLE_DEG, end=0)], fillet=0), angle=ELBOW_ANGLE_DEG)
rib = s3d.at(s3d.cylinder("Rib", RIB_HEIGHT, PIPE_THICKNESS), x=(OUTER_RADIUS - PIPE_THICKNESS / 2) * math.cos(math.radians(MID_ANGLE)), y=0, z=(OUTER_RADIUS - PIPE_THICKNESS / 2) * math.sin(math.radians(MID_ANGLE)), ry=MID_ANGLE)
s3d.join(base, rib)
s3d.transform(base, x=-27.56, y=-9)