import sand3d as s3d
import math
PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 12.0
CENTRAL_HOLE_DIAMETER = 20.0
CENTRAL_HOLE_DEPTH = 8.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 6.0
BOSS_OFFSET = 30.0
BOSS_HOLE_DIAMETER = 4.0
BOSS_HOLE_DEPTH = 4.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 0.8
RIB_WIDTH = 10.0
RIB_HEIGHT = 3.0
RIB_SPACING = 20.0
BOSS_COUNTERBORE_DIAMETER = BOSS_HOLE_DIAMETER / 2 + 1.0
BOSS_RING_RADIUS = BOSS_OFFSET * math.sqrt(2)
plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
plate = s3d.at(plate, z=RIB_HEIGHT)
bosses = s3d.at(s3d.cylinder("Bosses", BOSS_RADIUS * 2, BOSS_HEIGHT), on=s3d.ring(4, BOSS_RING_RADIUS, start=45), z=PLATE_THICKNESS + RIB_HEIGHT)
plate = s3d.join(plate, bosses)
pads = s3d.at(s3d.box("UndersidePads", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=[s3d.Frame((0, 0, 0)), s3d.Frame((0, RIB_SPACING, 0)), s3d.Frame((RIB_SPACING, 0, 0)), s3d.Frame((-RIB_SPACING, 0, 0))])
plate = s3d.join(plate, pads)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER, depth=CENTRAL_HOLE_DEPTH, on=s3d.Frame((0, 0, PLATE_THICKNESS + RIB_HEIGHT)))
s3d.hole(plate, BOSS_HOLE_DIAMETER, depth=PLATE_THICKNESS + BOSS_HEIGHT, on=s3d.ring(4, BOSS_RING_RADIUS, start=45).move(z=PLATE_THICKNESS + BOSS_HEIGHT + RIB_HEIGHT), cbore=(BOSS_COUNTERBORE_DIAMETER, BOSS_HOLE_DEPTH))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top", angle=30)
s3d.fillet(plate, FILLET_RADIUS, edges="side")