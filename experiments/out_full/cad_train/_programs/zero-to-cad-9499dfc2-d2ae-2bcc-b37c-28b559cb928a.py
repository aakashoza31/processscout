import sand3d as s3d
import math

HEX_FLAT_TO_FLAT = 80.0
PLATE_THICKNESS = 5.0
FILLET_RADIUS = 2.0
MOUNTING_HOLE_DIAMETER = 5.0
MOUNTING_HOLE_RADIUS = 30.0
BEARING_HOLE_DIAMETER = 20.0
BOSS_DIAMETER = 25.0
BOSS_HEIGHT = 3.0
INNER_HEX_SCALE = 0.6
INNER_CUT_DEPTH = PLATE_THICKNESS / 2.0
RIB_WIDTH = 4.0
RIB_HEIGHT = PLATE_THICKNESS

hex_diameter = HEX_FLAT_TO_FLAT * 2.0 / math.sqrt(3)
inner_hex_diameter = hex_diameter * INNER_HEX_SCALE
plate = s3d.extrude("plate", s3d.polygon(6, hex_diameter), PLATE_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="side")
s3d.hole(plate, MOUNTING_HOLE_DIAMETER, on=s3d.ring(3, MOUNTING_HOLE_RADIUS))
s3d.hole(plate, BEARING_HOLE_DIAMETER)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
inner = s3d.at(s3d.extrude("inner hex recess", s3d.polygon(6, inner_hex_diameter), INNER_CUT_DEPTH), z=PLATE_THICKNESS + BOSS_HEIGHT - INNER_CUT_DEPTH)
s3d.cut(plate, inner)
