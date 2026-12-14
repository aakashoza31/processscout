import sand3d as s3d
import math

HEX_SIDE = 40.0
BLOCK_HEIGHT = 30.0
WALL_THICKNESS = 4.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_LENGTH = BLOCK_HEIGHT - 2 * WALL_THICKNESS
RIB_SPACING = 12.0
HOLE_DIAMETER = 5.0
FILLET_RADIUS = 2.0

body = s3d.extrude("Hexagonal shell", s3d.polygon(6, 2 * HEX_SIDE), BLOCK_HEIGHT)
s3d.fillet(body, FILLET_RADIUS, edges="side")
inner_apothem = HEX_SIDE * math.cos(math.radians(30)) - WALL_THICKNESS
inner_radius = inner_apothem / math.cos(math.radians(30))
cavity = s3d.extrude("Interior cavity", s3d.polygon(6, 2 * inner_radius), RIB_LENGTH)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.fillet(cavity, FILLET_RADIUS, edges="side")
s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIAMETER)
ribs = s3d.at(s3d.box("Internal rib", RIB_WIDTH, RIB_HEIGHT, RIB_LENGTH), on=s3d.grid(3, 3, RIB_SPACING, RIB_SPACING), z=WALL_THICKNESS)
s3d.join(body, ribs)
