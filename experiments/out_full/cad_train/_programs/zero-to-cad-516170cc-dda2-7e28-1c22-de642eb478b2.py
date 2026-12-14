import sand3d as s3d

BLOCK_WIDTH = 80.0
BLOCK_HEIGHT = 60.0
BLOCK_THICKNESS = 6.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 40.0
SLOT_SPACING = 20.0
SENSOR_HOLE_DIAMETER = 10.0
SENSOR_HOLE_DEPTH = 5.0
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 20.0
RIB_THICKNESS = 2.0
RIB_OFFSET = 15.0
CUTTER_CLEARANCE = BLOCK_THICKNESS
RIB_OVERLAP = BLOCK_THICKNESS / 1000

plate = s3d.box("ParametricPlate", BLOCK_WIDTH, BLOCK_HEIGHT, BLOCK_THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE)
s3d.at(plate, z=0)
s3d.hole(plate, SLOT_WIDTH, depth=None, on=[(-SLOT_SPACING, 0), (0, 0), (SLOT_SPACING, 0)])
# The slots are rectangular rather than round-ended; cut their shared profile through the plate.
s3d.cut(plate, s3d.at(s3d.extrude("slot_cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), BLOCK_THICKNESS + 2 * CUTTER_CLEARANCE), x=-SLOT_SPACING, z=-CUTTER_CLEARANCE), s3d.at(s3d.extrude("slot_cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), BLOCK_THICKNESS + 2 * CUTTER_CLEARANCE), z=-CUTTER_CLEARANCE), s3d.at(s3d.extrude("slot_cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), BLOCK_THICKNESS + 2 * CUTTER_CLEARANCE), x=SLOT_SPACING, z=-CUTTER_CLEARANCE))
# Blind hole opens on the underside and ends one millimetre below the top face.
s3d.hole(plate, SENSOR_HOLE_DIAMETER, depth=SENSOR_HOLE_DEPTH, on=s3d.Frame((0, 0, 0), normal=(0, 0, -1)))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS + RIB_OVERLAP), on=s3d.grid(2, 1, 2 * RIB_OFFSET), x=0, y=-BLOCK_HEIGHT / 2 + RIB_HEIGHT / 2, z=-RIB_THICKNESS - RIB_OVERLAP + RIB_OVERLAP)
s3d.join(plate, ribs)
