import sand3d as s3d
import math

THICKNESS = 7.0
OUTER_RING_RADIUS = 14.0
CENTER_HOLE_RADIUS = 11.0
LOBE_RADIUS = 7.0
LOBE_X = 15.38
LOBE_Y = 5.98
END_X = 22.38
EDGE_ROUND = 2.0

part = s3d.extrude("part", s3d.circle(2 * OUTER_RING_RADIUS), THICKNESS)
lobes = s3d.extrude("lobe", s3d.circle(2 * LOBE_RADIUS), THICKNESS)
lobes = s3d.at(lobes, on=[s3d.Frame((LOBE_X, LOBE_Y, 0)), s3d.Frame((LOBE_X, -LOBE_Y, 0)), s3d.Frame((-LOBE_X, LOBE_Y, 0)), s3d.Frame((-LOBE_X, -LOBE_Y, 0))])
bridges = s3d.extrude("end bridge", s3d.rect(END_X - LOBE_X, 2 * LOBE_Y), THICKNESS)
bridges = s3d.at(bridges, on=[s3d.Frame(((END_X + LOBE_X) / 2, 0, 0)), s3d.Frame((-(END_X + LOBE_X) / 2, 0, 0))])
s3d.join(part, lobes, bridges)
s3d.hole(part, 2 * CENTER_HOLE_RADIUS)
s3d.fillet(part, EDGE_ROUND, edges="top")