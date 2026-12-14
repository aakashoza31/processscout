import sand3d as s3d
import math

GEAR_DIAMETER = 80.0
GEAR_THICKNESS = 15.0
BORE_DIAMETER = 20.0
NUM_TEETH = 30
TOOTH_HEIGHT = 5.0
TOOTH_WIDTH = 3.0
BEARING_SEAT_DIAMETER = 30.0
BEARING_SEAT_DEPTH = 4.0
CHAMFER_SIZE = 0.5
GROOVE_OUTER_DIA = 70.0
GROOVE_INNER_DIA = 66.0
GROOVE_DEPTH = 2.0

gear = s3d.cylinder("Gear", GEAR_DIAMETER, GEAR_THICKNESS)
s3d.hole(gear, BORE_DIAMETER, cbore=(BEARING_SEAT_DIAMETER, BEARING_SEAT_DEPTH))
s3d.chamfer(gear, CHAMFER_SIZE, angle=1.0)
outer_cut = s3d.at(s3d.cylinder("Outer groove cut", GROOVE_OUTER_DIA, GROOVE_DEPTH), z=GEAR_THICKNESS / 2 - GROOVE_DEPTH)
inner_cut = s3d.at(s3d.cylinder("Inner groove cut", GROOVE_INNER_DIA, GROOVE_DEPTH), z=GEAR_THICKNESS / 2 - GROOVE_DEPTH / 2)
s3d.cut(gear, outer_cut, inner_cut)
slots = s3d.extrude("Tooth slot", s3d.rect(TOOTH_WIDTH, TOOTH_HEIGHT), TOOTH_HEIGHT)
slots = s3d.at(slots, on=s3d.ring(NUM_TEETH, GEAR_DIAMETER / 2 - TOOTH_HEIGHT / 2), z=GEAR_THICKNESS - TOOTH_HEIGHT)
s3d.cut(gear, slots)