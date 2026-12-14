import sand3d as s3d
import math

BLADE_LENGTH = 80.0
BLADE_CHORD_ROOT = 20.0
BLADE_CHORD_TIP = 10.0
ROOT_RADIUS = 5.0
SHELL_THICKNESS = 0.8
CHAMFER_DISTANCE = 0.3
RELIEF_CUT_WIDTH = 15.0
RELIEF_CUT_DEPTH = 3.0
RELIEF_CUT_RADIAL_OFFSET = 20.0
RELIEF_CUT_EXTRUDE = 5.0

outer_root_radius = ROOT_RADIUS + BLADE_CHORD_ROOT
outer_tip_radius = ROOT_RADIUS + BLADE_CHORD_TIP
profile = s3d.poly([
    (outer_root_radius, 0),
    s3d.arc(center=(5.95, 16.49), r=25.961, start=-39.48, end=45.2),
    (outer_tip_radius, BLADE_LENGTH * 0.5),
    (ROOT_RADIUS, BLADE_LENGTH),
    (ROOT_RADIUS + SHELL_THICKNESS, BLADE_LENGTH),
    (outer_tip_radius + SHELL_THICKNESS, BLADE_LENGTH * 0.5),
    s3d.arc(center=(5.95, 16.49), r=25.161, start=45.2, end=-39.48),
    (outer_root_radius - SHELL_THICKNESS, 0),
])
blade = s3d.revolve("BladeShell", profile)
relief = s3d.box("ReliefCutter", RELIEF_CUT_WIDTH, RELIEF_CUT_EXTRUDE + SHELL_THICKNESS * 2, RELIEF_CUT_DEPTH)
relief = s3d.at(relief, x=ROOT_RADIUS + RELIEF_CUT_RADIAL_OFFSET, y=RELIEF_CUT_EXTRUDE/2, z=-RELIEF_CUT_DEPTH/2)
s3d.cut(blade, relief)