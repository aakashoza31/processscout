import sand3d as s3d
import math

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 50.0
PLATE_THICKNESS = 5.0
DOME_RADIUS = 15.0
DOME_HEIGHT = 8.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 6.0
SLOT_OFFSET = 20.0
HOLE_DIAMETER = 8.0
HOLE_SPACING = 30.0
CHAMFER_DIST = 0.5
RIB_THICKNESS = 2.0
TOTAL_THICKNESS = PLATE_THICKNESS + DOME_HEIGHT

plate = s3d.box("plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
dome = s3d.revolve("dome", [(0, 0), (DOME_RADIUS, 0), s3d.arc(center=(9.12, 2), r=6.21, start=-18.77, end=105.07), (0, DOME_HEIGHT)])
dome = s3d.at(dome, z=PLATE_THICKNESS)
s3d.join(plate, dome)
slots = s3d.extrude("slots", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), TOTAL_THICKNESS + PLATE_THICKNESS)
slots = s3d.at(slots, y=SLOT_OFFSET, z=-PLATE_THICKNESS)
slots2 = s3d.at(s3d.copy(slots), y=-SLOT_OFFSET)
s3d.cut(plate, slots, slots2)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING))
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, PLATE_HEIGHT, TOTAL_THICKNESS), x=PLATE_WIDTH / 2 - RIB_THICKNESS / 2, z=0)
rib2 = s3d.transform(s3d.copy(ribs), mirror="x")
s3d.join(plate, ribs, rib2)
s3d.chamfer(plate, CHAMFER_DIST, angle=5)
