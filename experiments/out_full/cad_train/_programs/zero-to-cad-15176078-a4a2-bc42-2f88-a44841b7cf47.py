import sand3d as s3d
import math

JAW_LENGTH = 60.0
JAW_HEIGHT = 30.0
JAW_THICKNESS = 8.0
BASE_RADIUS = 10.0
FILLET_RADIUS = 0.5
RAMP_PITCH = 10.0
RAMP_TURNS = 3
RAMP_DEPTH = 3.0

OUTER_RADIUS = BASE_RADIUS + JAW_THICKNESS
CAVITY_DEPTH = JAW_LENGTH - JAW_HEIGHT
RAMP_CENTER_X = BASE_RADIUS + JAW_THICKNESS / 2 - RAMP_DEPTH / 2
RAMP_WIDTH = RAMP_PITCH / 2
RAMP_HEIGHT = RAMP_TURNS * RAMP_PITCH
RAMP_ANGLE = 360 * RAMP_TURNS

jaw = s3d.cylinder("Revolved jaw", 2 * OUTER_RADIUS, JAW_LENGTH)
jaw = s3d.at(jaw, z=JAW_HEIGHT - JAW_LENGTH)
cavity = s3d.cylinder("Cavity", 2 * BASE_RADIUS, CAVITY_DEPTH)
cavity = s3d.at(cavity, z=-CAVITY_DEPTH)
s3d.cut(jaw, cavity)

ramp_path = s3d.helix(RAMP_PITCH, RAMP_PITCH, RAMP_HEIGHT)
ramp_profile = s3d.rect(RAMP_DEPTH, RAMP_WIDTH)
ramp_tool = s3d.sweep("Twisted ramp cutter", ramp_profile, ramp_path)
ramp_tool = s3d.at(ramp_tool, x=RAMP_CENTER_X, z=JAW_HEIGHT)
s3d.cut(jaw, ramp_tool)
s3d.fillet(jaw, FILLET_RADIUS, edges="all")