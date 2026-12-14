import sand3d as s3d

HALF_SIDE = 38.1
PLATE_THICKNESS = 1.524
PLATE_OFFSET = 25.4
EAR_CENTER_OFFSET = 25.4
EAR_RADIUS = 8.255
HOLE_RADIUS = 1.905
LUG_EXTENSION = 6.35
LUG_WIDTH = 12.7
SLOT_WIDTH = 6.604
SLOT_HEIGHT = 1.524
SLOT_OFFSET = 31.75
EDGE_SLOT_SIDE_OFFSET = 15.875
SMALL_SLOT_SIDE_OFFSET = 22.225
CUTTER_OVERHANG = 1

plate = s3d.extrude("plate", s3d.rect(2 * HALF_SIDE, 2 * HALF_SIDE), PLATE_THICKNESS)
lug_center = HALF_SIDE + LUG_EXTENSION / 2
ear_center = HALF_SIDE + LUG_EXTENSION
lug = s3d.extrude("lug", s3d.rect(LUG_EXTENSION + 0.02, LUG_WIDTH), PLATE_THICKNESS)
# The eight lug frames are the two positions on each of four rotated sides.
lug_frames = [s3d.Frame((lug_center, EAR_CENTER_OFFSET, 0)), s3d.Frame((lug_center, -EAR_CENTER_OFFSET, 0)), s3d.Frame((-EAR_CENTER_OFFSET, lug_center, 0)).turn(rz=90), s3d.Frame((EAR_CENTER_OFFSET, lug_center, 0)).turn(rz=90), s3d.Frame((-lug_center, -EAR_CENTER_OFFSET, 0)).turn(rz=180), s3d.Frame((-lug_center, EAR_CENTER_OFFSET, 0)).turn(rz=180), s3d.Frame((EAR_CENTER_OFFSET, -lug_center, 0)).turn(rz=270), s3d.Frame((-EAR_CENTER_OFFSET, -lug_center, 0)).turn(rz=270)]
plate = s3d.join(plate, s3d.at(lug, on=lug_frames))
ear = s3d.cylinder("ear", 2 * EAR_RADIUS, PLATE_THICKNESS)
# Each ear and its hole is paired across four sides and two positions per side.
ear_frames = [s3d.Frame((ear_center, EAR_CENTER_OFFSET, 0)), s3d.Frame((ear_center, -EAR_CENTER_OFFSET, 0)), s3d.Frame((-EAR_CENTER_OFFSET, ear_center, 0)), s3d.Frame((EAR_CENTER_OFFSET, ear_center, 0)), s3d.Frame((-ear_center, -EAR_CENTER_OFFSET, 0)), s3d.Frame((-ear_center, EAR_CENTER_OFFSET, 0)), s3d.Frame((EAR_CENTER_OFFSET, -ear_center, 0)), s3d.Frame((-EAR_CENTER_OFFSET, -ear_center, 0))]
plate = s3d.join(plate, s3d.at(ear, on=ear_frames))
s3d.hole(plate, 2 * HOLE_RADIUS, on=ear_frames)
slot_tool = s3d.extrude("edge slot", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), PLATE_THICKNESS + 2 * CUTTER_OVERHANG)
# Large slots repeat at both offsets on each of the four edges.
slot_frames = [s3d.Frame((SLOT_OFFSET, EDGE_SLOT_SIDE_OFFSET, -CUTTER_OVERHANG)), s3d.Frame((SLOT_OFFSET, -EDGE_SLOT_SIDE_OFFSET, -CUTTER_OVERHANG)), s3d.Frame((-SLOT_OFFSET, EDGE_SLOT_SIDE_OFFSET, -CUTTER_OVERHANG)), s3d.Frame((-SLOT_OFFSET, -EDGE_SLOT_SIDE_OFFSET, -CUTTER_OVERHANG)), s3d.Frame((-EDGE_SLOT_SIDE_OFFSET, SLOT_OFFSET, -CUTTER_OVERHANG)).turn(rz=90), s3d.Frame((EDGE_SLOT_SIDE_OFFSET, SLOT_OFFSET, -CUTTER_OVERHANG)).turn(rz=90), s3d.Frame((-EDGE_SLOT_SIDE_OFFSET, -SLOT_OFFSET, -CUTTER_OVERHANG)).turn(rz=90), s3d.Frame((EDGE_SLOT_SIDE_OFFSET, -SLOT_OFFSET, -CUTTER_OVERHANG)).turn(rz=90)]
plate = s3d.cut(plate, s3d.at(slot_tool, on=slot_frames))
small_tool = s3d.extrude("small slot", s3d.rect(2.54, SLOT_HEIGHT), PLATE_THICKNESS + 2 * CUTTER_OVERHANG)
# Short slots use the same four-edge symmetry at their remaining positions.
small_frames = [s3d.Frame((SLOT_OFFSET, SMALL_SLOT_SIDE_OFFSET, -CUTTER_OVERHANG)), s3d.Frame((SLOT_OFFSET, -SMALL_SLOT_SIDE_OFFSET, -CUTTER_OVERHANG)), s3d.Frame((-SLOT_OFFSET, SMALL_SLOT_SIDE_OFFSET, -CUTTER_OVERHANG)), s3d.Frame((-SLOT_OFFSET, -SMALL_SLOT_SIDE_OFFSET, -CUTTER_OVERHANG)), s3d.Frame((-SMALL_SLOT_SIDE_OFFSET, SLOT_OFFSET, -CUTTER_OVERHANG)).turn(rz=90), s3d.Frame((SMALL_SLOT_SIDE_OFFSET, SLOT_OFFSET, -CUTTER_OVERHANG)).turn(rz=90), s3d.Frame((-SMALL_SLOT_SIDE_OFFSET, -SLOT_OFFSET, -CUTTER_OVERHANG)).turn(rz=90), s3d.Frame((SMALL_SLOT_SIDE_OFFSET, -SLOT_OFFSET, -CUTTER_OVERHANG)).turn(rz=90)]
s3d.cut(plate, s3d.at(small_tool, on=small_frames))