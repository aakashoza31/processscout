import sand3d as s3d
import math

PIPE_LENGTH = 80.0
PIPE_OUTER_DIA = 30.0
WALL_THICKNESS = 2.0
HELIX_PITCH = 15.0
CHANNEL_RADIUS = 1.5
COUNTERBORE_DIA = 8.0
COUNTERBORE_DEPTH = 5.0
CHAMFER_DIST = 0.8

inner_radius = PIPE_OUTER_DIA / 2 - WALL_THICKNESS
helix_radius = inner_radius - 1.0
helix_turns = PIPE_LENGTH / HELIX_PITCH
body = s3d.box("Pipe", PIPE_OUTER_DIA, PIPE_OUTER_DIA, PIPE_LENGTH)
s3d.hole(body, inner_radius * 2)
s3d.chamfer(body, CHAMFER_DIST, angle=30, edges="top")
channel = s3d.wire("Helical channel cutter", s3d.helix(2 * helix_radius, HELIX_PITCH, PIPE_LENGTH), CHANNEL_RADIUS * 2)
channel = s3d.at(channel, z=0)
s3d.cut(body, channel)