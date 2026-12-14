import sand3d as s3d
PLATE_WIDTH = 300.0
PLATE_HEIGHT = 50.0
PLATE_THICKNESS = 12.0
NOTCH_WIDTH = 12.0
NOTCH_HEIGHT = 15.0
HOLE_DIAMETER = 6.0
RECESS_DEPTH = 8.0
plate = s3d.box("plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
slot = s3d.box("slot", NOTCH_WIDTH, NOTCH_HEIGHT, 25.0)
slots = s3d.at(slot, on=s3d.grid(1, 2, 0, 35.0).move(x=-PLATE_WIDTH/2+NOTCH_WIDTH/2))
s3d.cut(plate, slots)
recess_tool = s3d.cylinder("recess tool", HOLE_DIAMETER, RECESS_DEPTH)
recesses = s3d.at(recess_tool, z=PLATE_THICKNESS-RECESS_DEPTH, on=s3d.grid(2, 2, 112.0, 30.0).move(x=24.0))
s3d.cut(plate, recesses)
s3d.hole(plate, HOLE_DIAMETER, on=(80.0, 0.0))