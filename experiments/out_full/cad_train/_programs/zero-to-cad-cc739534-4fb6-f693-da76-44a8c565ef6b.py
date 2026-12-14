import sand3d as s3d
import math

OUTER_HEIGHT = 80.0
SECTION_COUNT = 6
HEIGHT_STEP = OUTER_HEIGHT / SECTION_COUNT
BASE_RADIUS = 30.0
TOP_RADIUS = 10.0
WALL_THICKNESS = 3.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 8.0
RIB_SPACING = 12.0
VENT_DIAMETER = 4.0
VENT_SPACING = 15.0
RIM_EXTRA = 2.0
RIM_THICKNESS = 2.0
CHAMFER_DIST = 0.8

TAPER_ANGLE = math.degrees(math.atan((BASE_RADIUS - TOP_RADIUS) / OUTER_HEIGHT))
outer = s3d.extrude("outer shell", s3d.circle(2 * BASE_RADIUS), OUTER_HEIGHT, taper=TAPER_ANGLE)
inner = s3d.extrude("inner cavity", s3d.circle(2 * (BASE_RADIUS - WALL_THICKNESS)), OUTER_HEIGHT, taper=TAPER_ANGLE)
shell = s3d.cut(outer, inner)

INNER_RADIUS = BASE_RADIUS - WALL_THICKNESS
RIB_COUNT = int((2 * INNER_RADIUS) / RIB_SPACING)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, OUTER_HEIGHT), on=s3d.ring(RIB_COUNT, INNER_RADIUS))
shell = s3d.join(shell, ribs)

rim = s3d.at(s3d.cylinder("rim", 2 * (BASE_RADIUS + RIM_EXTRA), RIM_THICKNESS), z=OUTER_HEIGHT - RIM_THICKNESS)
shell = s3d.join(shell, rim)