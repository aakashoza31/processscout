import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_HEIGHT = 20.0
STEP_LENGTH = 50.0
STEP_WIDTH = 40.0
STEP_HEIGHT = 10.0
CHAMFER_DISTANCE = 1.0
HEX_HOLE_FLAT = 12.0
HEX_HOLE_DEPTH = STEP_HEIGHT + 2.0
OCTAGON_HOLE_FLAT = 6.0
OCTAGON_PATTERN_RADIUS = 15.0
OCTAGON_COUNT = 6

base = s3d.box("Part", BASE_LENGTH, BASE_WIDTH, BASE_HEIGHT)
step = s3d.at(s3d.box("Step", STEP_LENGTH, STEP_WIDTH, STEP_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, step)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="side")
hex_profile = s3d.polygon(6, HEX_HOLE_FLAT / math.cos(math.pi / 6))
hex_tool = s3d.at(s3d.extrude("Hexagonal blind-hole cutter", hex_profile, HEX_HOLE_DEPTH), z=BASE_HEIGHT + STEP_HEIGHT - HEX_HOLE_DEPTH)
s3d.cut(base, hex_tool)
octagon_profile = s3d.polygon(8, OCTAGON_HOLE_FLAT / math.cos(math.pi / 8))
octagon_tool = s3d.extrude("Octagonal through-hole cutter", octagon_profile, BASE_HEIGHT + STEP_HEIGHT + 2 * (BASE_HEIGHT + STEP_HEIGHT))
octagon_tool = s3d.at(octagon_tool, z=-(BASE_HEIGHT + STEP_HEIGHT))
s3d.cut(base, s3d.at(octagon_tool, on=s3d.ring(OCTAGON_COUNT, OCTAGON_PATTERN_RADIUS)))