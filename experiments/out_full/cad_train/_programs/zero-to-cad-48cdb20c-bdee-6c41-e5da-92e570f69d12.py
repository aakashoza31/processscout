import sand3d as s3d
import math

NUM_TEETH = 12
ROOT_RADIUS = 30.0
TOOTH_DEPTH = 4.0
OUTER_RADIUS = ROOT_RADIUS + TOOTH_DEPTH
GEAR_THICKNESS = 10.0
TWIST_ANGLE = 30.0
HOLE_DIAMETER = 2.5
NUM_HOLE_ROWS = 6
HOLE_RADIUS = HOLE_DIAMETER / 2.0
SLOT_WIDTH = 1.2
SLOT_LENGTH = 9.0
FILLET_RADIUS = 0.4

profile = s3d.poly([(ROOT_RADIUS, 0), (OUTER_RADIUS * math.cos(math.pi / NUM_TEETH), OUTER_RADIUS * math.sin(math.pi / NUM_TEETH)), (ROOT_RADIUS * math.cos(2 * math.pi / NUM_TEETH), ROOT_RADIUS * math.sin(2 * math.pi / NUM_TEETH)), (OUTER_RADIUS * math.cos(3 * math.pi / NUM_TEETH), OUTER_RADIUS * math.sin(3 * math.pi / NUM_TEETH)), (ROOT_RADIUS * math.cos(4 * math.pi / NUM_TEETH), ROOT_RADIUS * math.sin(4 * math.pi / NUM_TEETH)), (OUTER_RADIUS * math.cos(5 * math.pi / NUM_TEETH), OUTER_RADIUS * math.sin(5 * math.pi / NUM_TEETH)), (ROOT_RADIUS * math.cos(6 * math.pi / NUM_TEETH), ROOT_RADIUS * math.sin(6 * math.pi / NUM_TEETH)), (OUTER_RADIUS * math.cos(7 * math.pi / NUM_TEETH), OUTER_RADIUS * math.sin(7 * math.pi / NUM_TEETH)), (ROOT_RADIUS * math.cos(8 * math.pi / NUM_TEETH), ROOT_RADIUS * math.sin(8 * math.pi / NUM_TEETH)), (OUTER_RADIUS * math.cos(9 * math.pi / NUM_TEETH), OUTER_RADIUS * math.sin(9 * math.pi / NUM_TEETH)), (ROOT_RADIUS * math.cos(10 * math.pi / NUM_TEETH), ROOT_RADIUS * math.sin(10 * math.pi / NUM_TEETH)), (OUTER_RADIUS * math.cos(11 * math.pi / NUM_TEETH), OUTER_RADIUS * math.sin(11 * math.pi / NUM_TEETH)), (ROOT_RADIUS * math.cos(12 * math.pi / NUM_TEETH), ROOT_RADIUS * math.sin(12 * math.pi / NUM_TEETH)), (OUTER_RADIUS * math.cos(13 * math.pi / NUM_TEETH), OUTER_RADIUS * math.sin(13 * math.pi / NUM_TEETH)), (ROOT_RADIUS * math.cos(14 * math.pi / NUM_TEETH), ROOT_RADIUS * math.sin(14 * math.pi / NUM_TEETH)), (OUTER_RADIUS * math.cos(15 * math.pi / NUM_TEETH), OUTER_RADIUS * math.sin(15 * math.pi / NUM_TEETH)), (ROOT_RADIUS * math.cos(16 * math.pi / NUM_TEETH), ROOT_RADIUS * math.sin(16 * math.pi / NUM_TEETH)), (OUTER_RADIUS * math.cos(17 * math.pi / NUM_TEETH), OUTER_RADIUS * math.sin(17 * math.pi / NUM_TEETH)), (ROOT_RADIUS * math.cos(18 * math.pi / NUM_TEETH), ROOT_RADIUS * math.sin(18 * math.pi / NUM_TEETH)), (OUTER_RADIUS * math.cos(19 * math.pi / NUM_TEETH), OUTER_RADIUS * math.sin(19 * math.pi / NUM_TEETH)), (ROOT_RADIUS * math.cos(20 * math.pi / NUM_TEETH), ROOT_RADIUS * math.sin(20 * math.pi / NUM_TEETH)), (OUTER_RADIUS * math.cos(21 * math.pi / NUM_TEETH), OUTER_RADIUS * math.sin(21 * math.pi / NUM_TEETH)), (ROOT_RADIUS * math.cos(22 * math.pi / NUM_TEETH), ROOT_RADIUS * math.sin(22 * math.pi / NUM_TEETH)), (OUTER_RADIUS * math.cos(23 * math.pi / NUM_TEETH), OUTER_RADIUS * math.sin(23 * math.pi / NUM_TEETH))])
gear = s3d.extrude("Gear", profile, GEAR_THICKNESS, twist=TWIST_ANGLE)
s3d.hole(gear, HOLE_DIAMETER, on=s3d.ring(NUM_HOLE_ROWS, OUTER_RADIUS + 1.0))
slots = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_LENGTH, GEAR_THICKNESS * 3), on=[s3d.Frame((-(OUTER_RADIUS + 0.5) / math.sqrt(2), (OUTER_RADIUS + 0.5) / math.sqrt(2), -GEAR_THICKNESS)), s3d.Frame((-(OUTER_RADIUS + 0.5) / math.sqrt(2), -(OUTER_RADIUS + 0.5) / math.sqrt(2), -GEAR_THICKNESS)), s3d.Frame(((OUTER_RADIUS + 0.5) / math.sqrt(2), (OUTER_RADIUS + 0.5) / math.sqrt(2), -GEAR_THICKNESS)), s3d.Frame(((OUTER_RADIUS + 0.5) / math.sqrt(2), -(OUTER_RADIUS + 0.5) / math.sqrt(2), -GEAR_THICKNESS))])
s3d.cut(gear, slots)